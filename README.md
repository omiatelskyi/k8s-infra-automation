# Kubernetes Infrastructure Automation

Infrastructure automation for a small stateless service on Kubernetes:
declarative manifests (Deployment, Service, ConfigMap, HorizontalPodAutoscaler),
operations shell scripts for deployment, health checks and cleanup, and a
Python validator that checks every manifest for the fields production
readiness requires — resource limits, probes, replicas, labels — before
anything is applied to a cluster.

## Layout
- `manifests/` — Kubernetes YAML manifests
- `scripts/` — deploy, health-check and cleanup automation (bash)
- `validate_manifests.py` — manifest validator, pure Python, no cluster needed
- `test_validate.py` — validator tests against the shipped manifests

## Usage
```bash
python validate_manifests.py manifests/
bash scripts/deploy.sh          # kubectl apply -f manifests/
bash scripts/health-check.sh    # rollout status + endpoint probe
bash scripts/cleanup.sh         # remove the workload
```

## Tests
```bash
python -m unittest discover -v
bash -n scripts/*.sh
```

## Author
Oleksii Miatelskyi — Systems & Reliability Engineer, Port Alberni, BC, Canada.
