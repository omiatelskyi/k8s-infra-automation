#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
kubectl delete -f manifests/ --ignore-not-found
echo "Removed reliability-api workload"
