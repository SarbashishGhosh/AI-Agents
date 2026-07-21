import os
import requests


def create_hubspot_contact(email: str, firstname: str = "", lastname: str = "") -> dict:
    token = os.getenv("HUBSPOT_PRIVATE_APP_TOKEN")
    if not token:
        raise ValueError("HUBSPOT_PRIVATE_APP_TOKEN is not set")

    url = "https://api.hubapi.com/crm/v3/objects/contacts"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    payload = {
        "properties": {
            "email": email,
            "firstname": firstname,
            "lastname": lastname,
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=20)
    if response.status_code not in (200, 201):
        raise Exception(f"HubSpot API error: {response.text}")

    return response.json()