// Usage: node node/check.mjs example.com site
// Node.js 18+, no dependencies.
const API = "https://radarward.com/api/ucretsiz-kontrol";
const [site = "example.com", kind = "site"] = process.argv.slice(2); // site | ai | ssl | robots

async function call(url, options) {
  const response = await fetch(url, options);
  const body = await response.json();
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${body.error}`);
  return body;
}

const { id } = await call(API, {
  method: "POST",
  headers: { "content-type": "application/json" },
  body: JSON.stringify({ site, kind }),
});

let result;
for (let i = 0; i < 30; i++) {
  result = await call(`${API}/${id}`);
  if (["done", "failed"].includes(result.status)) break;
  await new Promise((resolve) => setTimeout(resolve, 2000));
}

console.log(result.summary);
for (const item of result.items) console.log(`- [${item.status}] ${item.title}: ${item.detail}`);
console.log(result.report_url);
