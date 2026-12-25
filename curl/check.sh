#!/bin/sh
# Usage: sh curl/check.sh example.com site
set -eu
SITE="${1:-example.com}"
KIND="${2:-site}" # site | ai | ssl | robots
API="https://radarward.com/api/ucretsiz-kontrol"

CREATED=$(curl -sS --fail-with-body -X POST "$API" \
  -H "Content-Type: application/json" \
  -d "{\"site\":\"$SITE\",\"kind\":\"$KIND\"}") || { echo "$CREATED" >&2; exit 1; }
ID=$(printf '%s' "$CREATED" | sed -n 's/.*"id":"\([^"]*\)".*/\1/p')

# Up to 30 polls, 2 seconds apart, until the status is final.
for _ in $(seq 30); do
  RESULT=$(curl -sS --fail-with-body "$API/$ID") || { echo "$RESULT" >&2; exit 1; }
  case "$RESULT" in
    *'"status":"done"'*|*'"status":"failed"'*) printf '%s\n' "$RESULT"; exit 0 ;;
  esac
  sleep 2
done
echo "Sonuç zamanında hazır olmadı: $API/$ID" >&2
exit 1
