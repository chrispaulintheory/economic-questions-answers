"use strict";
// One-time payment at t=0 plus a weekly payment from t=0 onward.
// No receipts or cash buffer. Offer only the amount needed on this date.
function simulate({initial, weekly, start, limit, credit}, weeks = 40) {
  const rows = [];
  let stock = 0, advances = 0, paid = 0;
  for (let week = 0; week < weeks; ++week) {
    const transfer = (week === 0 ? initial : 0) + weekly;
    const mature = week < 13 ? 0 : rows[week - 13].issue;
    const gross = transfer + mature;
    const issue = week < start ? gross : Math.min(gross, limit);
    const draw = credit ? gross - issue : 0;
    const gap = gross - issue - draw;
    if (gap) return {rows, stop: {week, transfer, mature, gross, issue, gap}};
    stock += issue - mature;
    advances += draw;
    paid += transfer;
    rows.push({week, transfer, mature, issue, draw, stock, advances, paid});
  }
  return {rows, stop: null};
}
if (typeof module !== "undefined") module.exports = simulate;
