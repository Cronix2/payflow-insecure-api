# Baseline de securite (etat initial)

- Commit analyse : `0f2413f3bf56eef0359a6a1c1d68d2db362a604f`
- Date : 2026-12-14 12:07:17 +01:00
- Analyse par : Clément Linossier

| Controle | Resultat initial |
|---|---|
| pytest | code de sortie 0 (voir pytest.txt) |
| Gitleaks (historique) | 5 secret(s) - gitleaks.json (valeurs masquees) |
| TruffleHog (historique) | 2 resultat(s), 0 verifie(s) - trufflehog.jsonl (valeurs masquees) |
| Semgrep | 3 resultat(s) - semgrep.json |
| Trivy FS | 28 CVE - ../../triage/trivy_initial_report.json |
| Image Docker | 1718 Mo, UID 0, outils : sh,bash,curl,wget,nc,vim,gcc,apt,pip, shell : True, CRITICAL 5 / HIGH 497 (corrigeables 183) |
| Checkov | voir checkov.txt |

## Versions des outils (images Docker epinglees)

| Outil | Image |
|---|---|
| Python | `python:3.12-slim` |
| Trufflehog | `trufflesecurity/trufflehog:3.100.1` |
| Checkov | `bridgecrew/checkov:3.4.14` |
| Trivy | `aquasec/trivy:0.77.0` |
| Semgrep | `semgrep/semgrep:1.189.0` |
| Gitleaks | `ghcr.io/gitleaks/gitleaks:v8.30.1` |