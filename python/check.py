"""Usage: python python/check.py example.com site

Python 3.9+, standard library only.
"""
import json
import sys
import time
import urllib.error
import urllib.request

API = "https://radarward.com/api/ucretsiz-kontrol"


def call(url, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json", "User-Agent": "radarward-examples/1.0"}
    request = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"HTTP {error.code}: {error.read().decode(errors='replace')}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    site = sys.argv[1] if len(sys.argv) > 1 else "example.com"
    kind = sys.argv[2] if len(sys.argv) > 2 else "site"  # site | ai | ssl | robots

    check_id = call(API, {"site": site, "kind": kind})["id"]
    for _ in range(30):
        result = call(f"{API}/{check_id}")
        if result["status"] in ("done", "failed"):
            break
        time.sleep(2)

    print(result["summary"])
    for item in result["items"]:
        print(f"- [{item['status']}] {item['title']}: {item['detail']}")
    print(result["report_url"])


if __name__ == "__main__":
    main()
