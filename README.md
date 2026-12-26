# Radarward API Examples

**English** · [Türkçe](README_TR.md)

Starter examples for the free, keyless website check API of [Radarward](https://radarward.com). Radarwardbot runs the check: technical SEO, security headers, speed, SSL and AI access.

| Example | Run | Requires |
| --- | --- | --- |
| [curl](curl/check.sh) | `sh curl/check.sh example.com site` | curl 7.76+ |
| [Node.js `fetch`](node/check.mjs) | `node node/check.mjs example.com site` | Node.js 18+ |
| [Python `urllib`](python/check.py) | `python python/check.py example.com site` | Python 3.9+ |
| [GitHub Actions](.github/workflows/example-post-deploy-check.yml) | **Actions → Example post-deploy check → Run workflow** | Nothing |

None of them needs a package installation.

> The API returns its `title`, `detail` and `summary` texts in Turkish, and some script messages are in Turkish too. Field names, status values and error codes are in English, so use those in your code.

## API overview

### 1. Start a check

`POST https://radarward.com/api/ucretsiz-kontrol`

```json
{ "site": "example.com", "kind": "site" }
```

Both fields are required. `kind` is one of:

| Value | Check | `score` |
| --- | --- | --- |
| `site` | General pre-check of the homepage | 0-100 |
| `ai` | AI crawler access and llms.txt | 0-100 |
| `ssl` | SSL certificate and domain expiry | `null` |
| `robots` | Googlebot access, noindex and robots.txt | `null` |

`201 Created`:

```json
{
  "id": "<id>",
  "json_url": "/api/ucretsiz-kontrol/<id>",
  "report_url": "/kontrol/<id>"
}
```

### 2. Get the result

`GET https://radarward.com/api/ucretsiz-kontrol/<id>`

`200 OK` (`example.com`, `ssl`, shortened):

```json
{
  "id": "<id>",
  "kind": "ssl",
  "target": "example.com",
  "url": "https://example.com",
  "checked_at": "2026-12-25T16:18:07.155Z",
  "score": null,
  "counts": { "bad": 0, "warn": 0, "ok": 3 },
  "items": [
    {
      "key": "ssl",
      "title": "SSL bitiş süresi",
      "status": "ok",
      "detail": "Sertifikanın bitmesine 59 gün var."
    }
  ],
  "error": null,
  "report_url": "https://radarward.com/kontrol/<id>",
  "status": "done",
  "summary": "example.com: Sorun bulunmadı. 0 düzeltilecek, 0 iyileştirilebilecek, 3 sorunsuz madde."
}
```

In this sample, `detail` says that the certificate expires in 59 days, and `summary` says that no problems were found.

- `status`: `done` means completed, `failed` means the site could not be checked. If the examples see any other value, they ask again every 2 seconds.
- `items[].status`: `bad`, `warn`, `ok` or `info`. `info` items are not included in `counts`.
- For `site`, `items` may contain only the most important items; the totals are in `counts`.
- The response also contains the `upgrade_url` and `next_step` fields.

### Errors

| Response | Meaning |
| --- | --- |
| `400 invalid_input` | A field is missing or `kind` is invalid |
| `400 domain_invalid` | Not a valid domain name |
| `400 invalid_id` | The ID format is wrong |
| `404 not_found` | Check not found |
| `429 rate_limited` | Too many checks were requested; wait for a while |
| `200`, `status: failed`, `error: robots_blocked` | robots.txt does not allow Radarwardbot |
| `200`, `status: failed`, `error: unreachable` | The site did not respond or the domain was not found |

No exact rate limit is published. Do not run the examples in a loop or in frequently scheduled jobs. The same request within a short time may return the previous result; see the `checked_at` field. Anyone who has the link can open the result page.

## GitHub Actions

The workflow runs only when started manually (`workflow_dispatch`) and needs no secrets. Copy the file into the `.github/workflows/` folder of your own repository. The result is written to the job summary. If you select `fail_on_bad`, the job fails when there are items to fix.

## Continuous monitoring

This API is a one-time pre-check; it sends no alerts and keeps no history. For 24/7 monitoring, alerts and full site scans, see the [Radarward plans](https://radarward.com/fiyatlandirma). For the REST API with a key, see the [API documentation](https://radarward.com/api-belgesi).

To connect your AI assistant, use the [MCP server](https://github.com/Radarwardbot/radarward-mcp), available on Pro and above. It has read and write tools. Existing keys stay read-only; the write tools need a key created with **Okuma ve yazma** (read and write) access.

## Related repositories

- [radarward-skills](https://github.com/Radarwardbot/radarward-skills): Free check skill for AI agents
- [radarward-mcp](https://github.com/Radarwardbot/radarward-mcp): MCP server guide and templates
- [radarward-check](https://github.com/Radarwardbot/radarward-check): Free open-source command-line tool and GitHub Action for a one-time website check
- [awesome-website-monitoring](https://github.com/Radarwardbot/awesome-website-monitoring): Curated list of tools and resources for technical SEO and website monitoring

## License

[MIT](LICENSE)
