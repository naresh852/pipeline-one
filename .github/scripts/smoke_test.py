import os
import sys
import msal
import requests

env = os.environ["ENV_URL"].rstrip("/")
app = msal.ConfidentialClientApplication(
    os.environ["CLIENT_ID"],
    authority=f"https://login.microsoftonline.com/{os.environ['TENANT_ID']}",
    client_credential=os.environ["CLIENT_SECRET"],
)
result = app.acquire_token_for_client(scopes=[f"{env}/.default"])
token = result.get("access_token")
if not token:
    print(f"Auth failed: {result.get('error_description')}")
    sys.exit(1)

r = requests.get(
    f"{env}/api/data/v9.2/nar_servicerequests?$top=1",
    headers={"Authorization": f"Bearer {token}"},
    timeout=15,
)
print(f"Smoke test HTTP status: {r.status_code}")
sys.exit(0 if r.status_code == 200 else 1)