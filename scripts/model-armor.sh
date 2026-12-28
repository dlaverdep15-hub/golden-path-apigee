#!/usr/bin/env bash
# Crea o actualiza la plantilla de Model Armor. Variables: PROJECT_ID, REGION (opcional).
set -euo pipefail
: "${PROJECT_ID:?}"
REGION="${REGION:-us-central1}"
url="https://modelarmor.$REGION.rep.googleapis.com/v1/projects/$PROJECT_ID/locations/$REGION/templates"
auth="Authorization: Bearer $(gcloud auth print-access-token)"
code="$(curl -sS -o /dev/null -w '%{http_code}' -H "$auth" "$url/gp-gemini")"
case "$code" in
  200) method=PATCH; target="$url/gp-gemini?updateMask=filterConfig,templateMetadata" ;;
  404) method=POST; target="$url?templateId=gp-gemini" ;;
  *) echo "No se pudo consultar la plantilla (HTTP $code)." >&2; exit 1 ;;
esac
curl -sSf -o /dev/null -X "$method" "$target" -H "$auth" -H "Content-Type: application/json" \
  --data @seguridad/model-armor.json
echo "Plantilla gp-gemini al día."
