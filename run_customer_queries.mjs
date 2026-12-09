import { strict as assert } from "node:assert";
import { spawnSync } from "node:child_process";
import { readFile, writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { PGlite } from "@electric-sql/pglite";

const python = process.env.PYTHON_EXECUTABLE || "python";
const prepared = spawnSync(python, [fileURLToPath(new URL("prepare_sql_data.py", import.meta.url))],
    { encoding: "utf8", maxBuffer: 4000000 });
if (prepared.status !== 0) throw Error("Data preparation failed. Install pandas in the selected Python environment.");
const sql = await readFile(new URL("customer_behavior_sql_queries.sql", import.meta.url), "utf8");
const db = new PGlite();
try {
    await db.exec(`CREATE TABLE customer (
       customer_id integer PRIMARY KEY, gender text, purchase_amount numeric,
       discount_applied text, item_purchased text, review_rating numeric, shipping_type text,
       subscription_status text, previous_purchases integer, category text, age_group text
    )`);
    await db.query("COPY customer FROM '/dev/blob' WITH (FORMAT csv, HEADER true)", [],
        { blob: new Blob([prepared.stdout]) });
    const results = await db.exec(sql);
    const queries = results.filter(result => result.fields.length);
    assert.equal(queries.length, 10);
    assert.equal(queries[0].rows.reduce((total, row) => total + Number(row.revenue), 0), 233081);
    assert.equal(queries[4].rows.reduce((total, row) => total + Number(row.total_customers), 0), 3900);
    assert.equal(queries[6].rows.reduce((total, row) => total + Number(row["Number of Customers"]), 0), 3900);
    assert.equal(queries[9].rows.reduce((total, row) => total + Number(row.total_revenue), 0), 233081);
    await writeFile(new URL("verified-query-results.json", import.meta.url),
        JSON.stringify(queries.map(result => result.rows), null, 2) + "\n");
    console.log("All 10 PostgreSQL queries ran. Both revenue splits and both customer totals reconciled.");
} finally {
    await db.close();
}
