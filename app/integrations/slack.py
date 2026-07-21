import os
import requests


def send_slack_message(channel: str, text: str) -> dict:
    token = os.getenv("SLACK_BOT_TOKEN")
    if not token:
        raise ValueError("SLACK_BOT_TOKEN is not set")

    url = "https://slack.com/api/chat.postMessage"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    payload = {
        "channel": channel,
        "text": text,
    }

    response = requests.post(url, headers=headers, json=payload, timeout=20)
    data = response.json()

    if not data.get("ok"):
        raise Exception(f"Slack API error: {data}")

    return data

