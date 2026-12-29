/*
 * CARTON-DEMO — finite, illustrative civilian stock arithmetic only.
 * Pure calculator: no DOM, storage, authority grant, transport or external effect.
 * Receipt at integer hour h arrives AFTER the consumption interval [h-1,h].
 */
(function (root, factory) {
  'use strict';
  const api = Object.freeze(factory());
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else if (root) root.PalpSim = api;
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  const IDS = Object.freeze(['WAIT', 'SIMULATED_SPLIT']);
  const nonnegative = (x, label) => {
    if (!Number.isSafeInteger(x) || x < 0) throw new RangeError(label + ': expected a nonnegative safe integer');
    return x;
  };
  function add(a, b) { return nonnegative(a + b, 'arithmetic sum'); }
  function prepare(fixture, scheduleId) {
    if (!fixture || typeof fixture !== 'object') throw new TypeError('Fixture is required');
    if (fixture.scenario_id !== 'CARTON-DEMO' ||
        fixture.status !== 'ILLUSTRATIVE_SYNTHETIC_ONLY' ||
        fixture.simulation_only !== true ||
        fixture.production_side_effect_authority !== false)
      throw new TypeError('Only the local, illustrative CARTON-DEMO fixture is allowed');
    if (!IDS.includes(scheduleId)) throw new RangeError('Unknown simulated schedule');
    const horizon = nonnegative(fixture.comparison_horizon_hours, 'horizon');
    if (horizon !== 96) throw new RangeError('Fixture horizon must be 96 hours');
    const initial = nonnegative(fixture.t0_stock, 'initial stock');
    const demand = nonnegative(fixture.demand_sheets_per_hour, 'hourly demand');
    if (!Number.isSafeInteger(horizon * demand))
      throw new RangeError('Cumulative demand exceeds safe integer precision');
    if (!Array.isArray(fixture.alternative_schedules) || fixture.alternative_schedules.length !== 2 ||
        IDS.some(id => fixture.alternative_schedules.filter(s => s && s.id === id).length !== 1))
      throw new TypeError('Expected exactly one WAIT and one SIMULATED_SPLIT schedule');
    const quantity = nonnegative(fixture.original_promise && fixture.original_promise.quantity, 'order quantity');
    const schedules = new Map();
    for (const schedule of fixture.alternative_schedules) {
      if (!Array.isArray(schedule.receipts)) throw new TypeError('Schedule receipts must be an array');
      const receipts = new Map();
      let total = 0;
      for (const row of schedule.receipts) {
        if (!row || typeof row !== 'object') throw new TypeError('Invalid receipt row');
        const h = nonnegative(row.hour, 'receipt hour');
        if (h < 1 || h > horizon) throw new RangeError('Receipt is outside modeled horizon');
        const q = nonnegative(row.quantity, 'receipt quantity');
        if (receipts.has(h)) throw new RangeError('Duplicate receipt hour');
        receipts.set(h, q);
        total = add(total, q);
      }
      if (total !== quantity) throw new RangeError('Schedules must reallocate the same original order quantity');
      add(initial, total);
      schedules.set(schedule.id, receipts);
    }
    return { initial, demand, horizon, receipts: schedules.get(scheduleId) };
  }
  function stepRows(fixture, scheduleId, stopHour) {
    const plan = prepare(fixture, scheduleId);
    if (!Number.isSafeInteger(stopHour) || stopHour < 0 || stopHour > plan.horizon)
      throw new RangeError('Hour must be an integer in [0,96]');
    const rows = [];
    let stock = plan.initial, unmet = 0, received = 0;
    rows.push({ stock, unmet, received, stockBeforeReceipt: stock, receipt: 0, hour: 0, scheduleId });
    for (let hour = 1; hour <= stopHour; hour++) {
      const served = Math.min(stock, plan.demand);
      const stockBeforeReceipt = stock - served;
      unmet = add(unmet, plan.demand - served);
      const receipt = plan.receipts.get(hour) || 0;
      stock = add(stockBeforeReceipt, receipt);
      received = add(received, receipt);
      rows.push({ stock, unmet, received, stockBeforeReceipt, receipt, hour, scheduleId });
    }
    return rows;
  }
  function calculate(fixture, scheduleId, hour) {
    const rows = stepRows(fixture, scheduleId, hour);
    return rows[rows.length - 1];
  }
  function timeline(fixture, scheduleId) {
    return stepRows(fixture, scheduleId, 96);
  }
  return { calculate, timeline };
});
