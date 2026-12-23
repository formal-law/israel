// Supply calendar facts only. The statute selects weekdays and clock times.
import {strict as assert} from "node:assert";

const hebrew = new Intl.DateTimeFormat("en-u-ca-hebrew", {
  month: "long", day: "numeric", timeZone: "UTC",
});
assert.equal(hebrew.resolvedOptions().calendar, "hebrew");

function yearRecord(year) {
  assert(Number.isInteger(year) && year >= 1900 && year < 10000);
  const days = [], facts = [];
  for (let d = new Date(Date.UTC(year, 2, 1)); d.getUTCMonth() < 10; d.setUTCDate(d.getUTCDate() + 1)) {
    const month = d.getUTCMonth() + 1;
    if (month > 4 && month < 9) continue;
    const n = d.getUTCDate();
    const weekday = d.getUTCDay();
    const h = hebrew.format(d);
    // Keep the neighbouring candidates for every comparison in these editions.
    const spring = (month === 3 && n >= 17 || month === 4 && n <= 2);
    const autumn = (month === 9 || month === 10);
    const row = [];
    if (spring && weekday === 5) row.push("שישי");
    if ((spring || autumn) && weekday === 0) row.push("ראשון");
    if (month === 10 && weekday === 1 && n <= 9) row.push("שני");
    if (month === 4 && n === 2) row.push("שני_באפריל");
    if (month === 10 && n === 1) row.push("אחד_באוקטובר");
    if (h === "10 Tishri") row.push("עשרה_בתשרי");
    if (h === "1 Tishri" || h === "2 Tishri") row.push("ראש_השנה");
    if (row.length === 0) continue;
    if (month === 3) row.push("במרס");
    if (month === 10) row.push("באוקטובר");
    const date = d.toISOString().slice(0,10).replaceAll("-", "");
    days.push(date);
    for (const name of row) facts.push(`yes ${name}(${date})`);
  }
  for (const [name, count] of [["ראש_השנה",2],["עשרה_בתשרי",1]]) {
    assert.equal(facts.filter(s => s.startsWith("yes " + name + "(")).length, count);
  }
  return ["type יום = " + days.join(", "), ...facts, ""].join("\n");
}

const years = process.argv.slice(2).map(Number);
assert(years.length);
if (years.length === 1) process.stdout.write(yearRecord(years[0]));
else console.log(JSON.stringify(Object.fromEntries(years.map(y => [y,yearRecord(y)]))));
