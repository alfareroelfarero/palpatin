'use strict';
// Run from repository root with: node [this script] [fixture path] [optional simulator JS path]
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const fixture = JSON.parse(fs.readFileSync(process.argv[2] || 'palp-stage14-candidate/docs/reader-paths/scenario_fixtures.json', 'utf8'));
const simPath = path.resolve(process.argv[3] || path.join(__dirname, 'simulator.js'));
const sim = require(simPath);
const frozenJSON = JSON.stringify(fixture);
const deepFreeze = o => { if (o && typeof o === 'object') { Object.values(o).forEach(deepFreeze); Object.freeze(o); } return o; };
deepFreeze(fixture);
let checks = 0;
const check = (condition, msg) => { assert.ok(condition, msg); checks++; };
const same = (a,b,msg) => { assert.deepEqual(a,b,msg); checks++; };
for (const id of ['WAIT','SIMULATED_SPLIT']) {
  const rows = sim.timeline(fixture,id);
  same(rows.length,97);
  let prevUnmet=0;
  for (let h=0;h<=96;h++) {
    // Independent closed-form oracle, not calculator or recorded checkpoint output.
    const expectedStock = id==='WAIT'
      ? (h===96?960:Math.max(720-10*h,0))
      : (h<48?720-10*h:(h<96?1200-10*h:720));
    const expectedUnmet = id==='WAIT' ? Math.max(10*h-720,0) : 0;
    const expectedReceived = id==='WAIT' ? (h===96?960:0) : (h<48?0:(h<96?480:960));
    const expectedReceipt = id==='WAIT' ? (h===96?960:0) : ((h===48||h===96)?480:0);
    const expected = {stock:expectedStock,unmet:expectedUnmet,received:expectedReceived,
      stockBeforeReceipt:expectedStock-expectedReceipt,receipt:expectedReceipt,hour:h,scheduleId:id};
    same(rows[h],expected,id+' oracle @ '+h);
    same(sim.calculate(fixture,id,h),expected,id+' random access @ '+h);
    check(rows[h].stock>=0,'nonnegative stock');
    check(rows[h].unmet>=prevUnmet,'unmet demand never fulfilled retroactively');
    same(rows[h].stock,720+rows[h].received-(10*h)+rows[h].unmet,'material balance');
    prevUnmet=rows[h].unmet;
  }
  for(const cp of fixture.checkpoint_results[id]) {
    const row=rows[cp.hour];
    same([row.stockBeforeReceipt,row.receipt,row.stock,row.unmet],
      [cp.stock_before_receipt,cp.receipt,cp.stock_after_receipt,cp.unmet_demand_cumulative],id+' checkpoint');
  }
}
same(JSON.stringify(fixture),frozenJSON,'fixture immutable');
function rejects(fn) { assert.throws(fn); checks++; }
for(const h of [-1,97,2.5,'48',NaN,Infinity,null]) rejects(()=>sim.calculate(fixture,'WAIT',h));
rejects(()=>sim.calculate(fixture,'ORDER',48));
const edit = f => {const copy=JSON.parse(frozenJSON); f(copy); return copy;};
[
 f=>{f.production_side_effect_authority=true;},
 f=>{f.simulation_only=false;},
 f=>{f.status='ACTUAL';},
 f=>{f.t0_stock=-1;},
 f=>{f.demand_sheets_per_hour=1.5;},
 f=>{f.comparison_horizon_hours=97;},
 f=>{f.alternative_schedules[0].receipts[0].quantity=961;},
 f=>{f.alternative_schedules[0].receipts[0].hour=97;},
 f=>{f.alternative_schedules[0].receipts[0].hour=0;},
 f=>{f.alternative_schedules[0].receipts.push({hour:96,quantity:0});}
].forEach(mutate=>rejects(()=>sim.calculate(edit(mutate),'WAIT',1)));
// Execute the browser-global module in a bare JS VM (not real browser), without provided DOM APIs.
const sandbox=vm.createContext({});
vm.runInContext(fs.readFileSync(simPath,'utf8'),sandbox,{timeout:1000});
same(typeof sandbox.PalpSim.calculate,'function');
same(JSON.parse(JSON.stringify(sandbox.PalpSim.calculate(fixture,'WAIT',96))),
  {stock:960,unmet:240,received:960,stockBeforeReceipt:0,receipt:960,hour:96,scheduleId:'WAIT'});
console.log(JSON.stringify({status:'PASS',checks,independent_oracle_rows:194,
  canonical_checkpoint_rows:10,invalid_inputs_rejected:18,scope:'local deterministic synthetic arithmetic; no browser, network or real ordering'},null,2));
