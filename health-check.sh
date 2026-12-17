#!/usr/bin/env bash
set -euo pipefail
kubectl rollout status deployment/reliability-api --timeout=60s
kubectl get pods -l app=reliability-api
kubectl get hpa reliability-api
echo "Health check complete"
