import os

APP_NAME = "PayFlow Merchant API (Intentionally Insecure Lab)"
APP_VERSION = "1.0.0"
DATABASE_PATH = os.getenv("PAYFLOW_DB_PATH", "/tmp/payflow.db")

# C1 - Secret Management : aucun secret dans le code.
# Les valeurs sont injectees a l'execution (variables d'environnement, Secret Kubernetes,
# GitHub Actions secrets, Secret Manager...). Aucune valeur par defaut : un secret absent
# vaut None et ne peut donc jamais "fuiter" depuis le depot.
JWT_SIGNING_KEY = os.getenv("PAYFLOW_JWT_SIGNING_KEY")
STRIPE_WEBHOOK_SECRET = os.getenv("PAYFLOW_STRIPE_WEBHOOK_SECRET")
