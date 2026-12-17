"""Validate Kubernetes manifests for production-readiness fields."""
import pathlib, sys
REQUIRED = {
    "Deployment": ["replicas:", "resources:", "limits:", "livenessProbe:", "readinessProbe:"],
    "Service": ["selector:", "ports:"],
    "ConfigMap": ["data:"],
    "HorizontalPodAutoscaler": ["minReplicas:", "maxReplicas:", "scaleTargetRef:"],
}
def manifest_kind(text: str) -> str:
    for line in text.splitlines():
        if line.strip().startswith("kind:"): return line.split(":",1)[1].strip()
    return ""
def validate_text(text: str) -> list:
    kind = manifest_kind(text); problems = []
    if not kind: return ["missing kind"]
    if "apiVersion:" not in text: problems.append("missing apiVersion")
    for field in REQUIRED.get(kind, []):
        if field not in text: problems.append(f"{kind}: missing {field}")
    return problems
def validate_dir(path) -> dict:
    results = {}
    for f in sorted(pathlib.Path(path).glob("*.yaml")):
        results[f.name] = validate_text(f.read_text())
    return results
def main():
    target = sys.argv[1] if len(sys.argv)>1 else "manifests"
    results = validate_dir(target); bad = 0
    for name, problems in results.items():
        print(name, "OK" if not problems else "PROBLEMS: " + "; ".join(problems)); bad += len(problems)
    raise SystemExit(1 if bad else 0)
if __name__=="__main__": main()

EXTRA_REQUIRED = {"Ingress": ["rules:", "host:"], "PodDisruptionBudget": ["minAvailable:", "selector:"]}
def validate_all(path):
    """Validate every manifest including optional production extras."""
    import pathlib as _p
    results={}
    for f in sorted(_p.Path(path).glob("*.yaml")):
        text=f.read_text(); problems=validate_text(text)
        kind=manifest_kind(text)
        for field in EXTRA_REQUIRED.get(kind, []):
            if field not in text: problems.append(f"{kind}: missing {field}")
        results[f.name]=problems
    return results
