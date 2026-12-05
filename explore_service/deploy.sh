#!/bin/sh
# Deploy the Exploratory tab's service to Cloud Run, in the review's Google Cloud project. From the repository's root:
#
#     sh explore_service/deploy.sh              # everything below, each step safe to repeat
#     sh explore_service/deploy.sh --redeploy   # only build and deploy again (after a new release: explore_tables.py first;
#                                               # after a change of the labour-market or exposure pages' data: explore_more_tables.py)
#
# What it sets up in the project (aireview-516423):
#   1. the services: Cloud Run, Cloud Build, Artifact Registry, Secret Manager (Check Grounding is on already)
#   2. a service account "explore-service" that may call the grounding check and read the two secrets, and nothing else
#   3. two secrets taken from the repository's .env and never printed: the Gemini key (EXPLORE_GEMINI_KEY if .env has
#      one, else GOOGLE_API_KEY) and the Turnstile secret (TURNSTILE_SECRET)
#   4. the log: no request log for this service (it would hold visitors' addresses, and the page says they are not
#      stored), and 90 days of retention for the stored questions, as the page says
#   5. the service "explore" in europe-west1, built from this folder: one instance at most (the visitors' limits and the
#      day's budget live in memory), a public address, the bot check required, 20 dollars of model spend a day (5 until 5 Dec 2026), 300
#      questions an hour from one internet address (20 until 5 Dec 2026: a room on one Wi-Fi shares one address)
#   6. dashboard/data/config.json: explore_api (the service's address) and explore_turnstile_sitekey
# Afterwards: commit dashboard/data/config.json; the tab works for visitors once the branch is merged and pushed.
# Needs: gcloud signed in as an owner of the project, and billing enabled on it.
# On a first run the build can fail with PERMISSION_DENIED for the default build account: its roles were granted seconds
# before and take a few minutes to hold. Run again with --redeploy (this happened on 2 Dec 2026; the second try passed).
set -eu

PROJECT=aireview-516423
REGION=europe-west1
SERVICE=explore
SA=explore-service
SA_EMAIL="$SA@$PROJECT.iam.gserviceaccount.com"
BUDGET="${DAILY_BUDGET_USD:-20}"
PER_HOUR="${QUESTIONS_PER_VISITOR_PER_HOUR:-300}"
ORIGINS="${ALLOWED_ORIGINS:-https://johanna-einsiedler.github.io}"
SITEKEY="0x4AAAAAAGbwQcaKSNasTlZ_"                                 # Turnstile's public site key (the secret one is in .env)

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/.." && pwd)
G="${GCLOUD:-$(command -v gcloud || echo /opt/homebrew/bin/gcloud)}"
g() { "$G" --project "$PROJECT" --quiet "$@"; }
env_val() { sed -n "s/^$1=//p" "$ROOT/.env" | head -1 | sed -e 's/^"//' -e 's/"$//' -e "s/^'//" -e "s/'\$//"; }

[ -f "$HERE/data/estimates.json" ] || { echo "explore_service/data/ is empty: run scripts/dashboard/explore_tables.py first"; exit 1; }

if [ "${1:-}" != "--redeploy" ]; then
  echo "1. services"
  g services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com secretmanager.googleapis.com discoveryengine.googleapis.com

  echo "2. service account"
  g iam service-accounts describe "$SA_EMAIL" >/dev/null 2>&1 || g iam service-accounts create "$SA" --display-name "Exploratory tab service" >/dev/null
  for role in roles/discoveryengine.viewer roles/serviceusage.serviceUsageConsumer; do   # the grounding check, and the right to bill it to this project
    g projects add-iam-policy-binding "$PROJECT" --member "serviceAccount:$SA_EMAIL" --role "$role" --condition None >/dev/null
  done
  NUMBER=$(g projects describe "$PROJECT" --format 'value(projectNumber)')                # the account that builds the container needs the builder's role
  g projects add-iam-policy-binding "$PROJECT" --member "serviceAccount:$NUMBER-compute@developer.gserviceaccount.com" --role roles/run.builder --condition None >/dev/null 2>&1 || echo "   (builder role not granted to the default build account; the deploy step says so if it matters)"

  echo "3. secrets"
  put_secret() {                                                    # name of the secret, value; a new version only when the value changed
    [ -n "$2" ] || { echo "   no value for $1 in .env"; exit 1; }
    g secrets describe "$1" >/dev/null 2>&1 || g secrets create "$1" --replication-policy automatic >/dev/null
    [ "$(g secrets versions access latest --secret "$1" 2>/dev/null || true)" = "$2" ] || printf '%s' "$2" | g secrets versions add "$1" --data-file=- >/dev/null
    g secrets add-iam-policy-binding "$1" --member "serviceAccount:$SA_EMAIL" --role roles/secretmanager.secretAccessor >/dev/null
  }
  KEY=$(env_val EXPLORE_GEMINI_KEY); [ -n "$KEY" ] || KEY=$(env_val GOOGLE_API_KEY)
  put_secret explore-gemini-key "$KEY"
  put_secret explore-turnstile-secret "$(env_val TURNSTILE_SECRET)"

  echo "4. log"
  g logging sinks describe _Default --format 'value(exclusions.name)' | grep -q explore-requests || \
    g logging sinks update _Default --add-exclusion "name=explore-requests,filter=resource.type=\"cloud_run_revision\" AND resource.labels.service_name=\"$SERVICE\" AND logName:\"run.googleapis.com%2Frequests\"" >/dev/null
  g logging buckets update _Default --location global --retention-days 90 >/dev/null
fi

echo "5. build and deploy (a few minutes)"
g run deploy "$SERVICE" --source "$HERE" --region "$REGION" \
  --service-account "$SA_EMAIL" --allow-unauthenticated \
  --min-instances 0 --max-instances 1 --concurrency 8 --cpu 1 --memory 1Gi --timeout 120 \
  --set-env-vars "^@^GOOGLE_CLOUD_PROJECT=$PROJECT@REQUIRE_TURNSTILE=1@DAILY_BUDGET_USD=$BUDGET@QUESTIONS_PER_VISITOR_PER_HOUR=$PER_HOUR@ALLOWED_ORIGINS=$ORIGINS" \
  --set-secrets "GOOGLE_API_KEY=explore-gemini-key:latest,TURNSTILE_SECRET=explore-turnstile-secret:latest"

URL=$(g run services describe "$SERVICE" --region "$REGION" --format 'value(status.url)')
echo "6. the service answers at $URL"
curl -s --max-time 60 "$URL/meta" | head -c 300; echo
python3 - "$ROOT/dashboard/data/config.json" "$URL" "$SITEKEY" <<'PY'
import json, sys
p, url, key = sys.argv[1:4]
cfg = json.load(open(p)); cfg["explore_api"] = url; cfg["explore_turnstile_sitekey"] = key
open(p, "w").write(json.dumps(cfg, indent=1))
print("   dashboard/data/config.json: explore_api and explore_turnstile_sitekey set")
PY
