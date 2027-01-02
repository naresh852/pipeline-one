import os
import sys
import requests

env = os.environ["ENV_URL"].rstrip("/")
token = os.environ["ACCESS_TOKEN"]

#r = requests.get(
#    f"{env}/api/data/v9.2/nar_servicerequests?$top=1",
#    headers={"Authorization": f"Bearer {token}"},
#    timeout=15,
#)

r = requests.get(
    f"{env}/api/data/v9.2/WhoAmI",
    headers={"Authorization": f"Bearer {token}"},
    timeout=15,
)

print(f"Smoke test HTTP status: {r.status_code}")
sys.exit(0 if r.status_code == 200 else 1)