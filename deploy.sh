#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 validate_manifests.py manifests/
kubectl apply -f manifests/
kubectl rollout status deployment/reliability-api --timeout=180s
echo "Deployed reliability-api"
