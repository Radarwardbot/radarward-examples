# Radarward API Örnekleri

[English](README.md) · **Türkçe**

[Radarward](https://radarward.com)'ın anahtarsız, ücretsiz site kontrolü API'si için başlangıç örnekleri. Kontrolü Radarwardbot yapar: teknik SEO, güvenlik başlıkları, hız, SSL ve yapay zekâ erişimi.

| Örnek | Çalıştırma | Gereken |
| --- | --- | --- |
| [curl](curl/check.sh) | `sh curl/check.sh example.com site` | curl 7.76+ |
| [Node.js `fetch`](node/check.mjs) | `node node/check.mjs example.com site` | Node.js 18+ |
| [Python `urllib`](python/check.py) | `python python/check.py example.com site` | Python 3.9+ |
| [GitHub Actions](.github/workflows/example-post-deploy-check.yml) | **Actions → Example post-deploy check → Run workflow** | Yok |

Hiçbiri paket kurulumu gerektirmez.

> API `title`, `detail` ve `summary` metinlerini Türkçe döndürür; bazı betik mesajları da Türkçedir. Alan adları, durum değerleri ve hata kodları İngilizcedir; kodunuzda bunları kullanın.

## API özeti

### 1. Kontrolü başlatın

`POST https://radarward.com/api/ucretsiz-kontrol`

```json
{ "site": "example.com", "kind": "site" }
```

İki alan da zorunludur. `kind` şunlardan biridir:

| Değer | Kontrol | `score` |
| --- | --- | --- |
| `site` | Ana sayfanın genel ön kontrolü | 0-100 |
| `ai` | Yapay zekâ botlarının erişimi ve llms.txt | 0-100 |
| `ssl` | SSL sertifikası ve alan adı süresi | `null` |
| `robots` | Googlebot erişimi, noindex ve robots.txt | `null` |

`201 Created`:

```json
{
  "id": "<id>",
  "json_url": "/api/ucretsiz-kontrol/<id>",
  "report_url": "/kontrol/<id>"
}
```

### 2. Sonucu alın

`GET https://radarward.com/api/ucretsiz-kontrol/<id>`

`200 OK` (`example.com`, `ssl`, kısaltılmış):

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

Bu örnekte `detail`, sertifikanın bitmesine 59 gün olduğunu; `summary`, sorun bulunmadığını söyler.

- `status`: `done` tamamlandı, `failed` site kontrol edilemedi. Örnekler başka bir değer görürse 2 saniye arayla yeniden sorar.
- `items[].status`: `bad`, `warn`, `ok` veya `info`. `info` maddeleri `counts` içinde yer almaz.
- `site` türünde `items` yalnızca öne çıkan maddeleri içerebilir; toplamlar `counts` alanındadır.
- Yanıtta ayrıca `upgrade_url` ve `next_step` alanları bulunur.

### Hatalar

| Yanıt | Anlamı |
| --- | --- |
| `400 invalid_input` | Alan eksik veya `kind` geçersiz |
| `400 domain_invalid` | Geçerli bir alan adı değil |
| `400 invalid_id` | Kimlik biçimi hatalı |
| `404 not_found` | Kontrol bulunamadı |
| `429 rate_limited` | Çok sayıda kontrol istendi; bir süre bekleyin |
| `200`, `status: failed`, `error: robots_blocked` | robots.txt Radarwardbot'a izin vermiyor |
| `200`, `status: failed`, `error: unreachable` | Site yanıt vermedi veya alan adı bulunamadı |

Kesin hız sınırı yayımlanmamıştır. Örnekleri döngüde veya sık aralıklı zamanlanmış işlerde çalıştırmayın. Kısa süre içinde aynı istek önceki sonucu döndürebilir; `checked_at` alanına bakın. Sonuç sayfasını bağlantıyı bilen herkes açabilir.

## GitHub Actions

Workflow yalnızca elle (`workflow_dispatch`) çalışır ve secret gerektirmez. Dosyayı kendi reponuzun `.github/workflows/` klasörüne kopyalayın. Sonuç iş özetine yazılır; `fail_on_bad` seçilirse düzeltilecek madde olduğunda iş başarısız olur.

## Sürekli izleme

Bu API tek seferlik bir ön kontroldür; uyarı göndermez ve geçmiş tutmaz. 7/24 izleme, uyarılar ve tam site taraması için [Radarward paketlerine](https://radarward.com/fiyatlandirma), anahtarlı REST API için [API belgesine](https://radarward.com/api-belgesi) bakın.

Yapay zekâ asistanınızı bağlamak için Pro ve üzeri paketlerdeki [MCP sunucusunu](https://github.com/Radarwardbot/radarward-mcp) kullanın. Okuma ve yazma araçları vardır. Eski anahtarlar salt okunur kalır; yazma araçları **Okuma ve yazma** erişimiyle oluşturulan bir anahtar ister.

## İlgili repolar

- [radarward-skills](https://github.com/Radarwardbot/radarward-skills): Yapay zekâ ajanları için ücretsiz kontrol skill'i
- [radarward-mcp](https://github.com/Radarwardbot/radarward-mcp): MCP sunucusu rehberi ve şablonları
- [radarward-check](https://github.com/Radarwardbot/radarward-check): Tek seferlik site kontrolü için ücretsiz, açık kaynaklı komut satırı aracı ve GitHub Action
- [awesome-website-monitoring](https://github.com/Radarwardbot/awesome-website-monitoring): Teknik SEO ve web sitesi izleme araçları ile kaynaklarının seçilmiş listesi

## Lisans

[MIT](LICENSE)
