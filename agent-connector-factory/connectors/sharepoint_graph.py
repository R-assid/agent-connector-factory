import os, requests

TENANT = os.getenv("MSFT_TENANT_ID")
CLIENT_ID = os.getenv("MSFT_CLIENT_ID")
CLIENT_SECRET = os.getenv("MSFT_CLIENT_SECRET")
SCOPES = os.getenv("GRAPH_SCOPES", "https://graph.microsoft.com/.default")
AUTH_URL = f"https://login.microsoftonline.com/{TENANT}/oauth2/v2.0/token"

def get_token():
    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": SCOPES,
        "grant_type": "client_credentials",
    }
    r = requests.post(AUTH_URL, data=data, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]

def search_sharepoint(query: str):
    token = get_token()
    url = "https://graph.microsoft.com/v1.0/search/query"
    body = {"requests": [{"entityTypes": ["driveItem","listItem","site","list"], "query": {"queryString": query}}]}
    r = requests.post(url, json=body, headers={"Authorization": f"Bearer {token}"}, timeout=30)
    r.raise_for_status()
    return r.json()
