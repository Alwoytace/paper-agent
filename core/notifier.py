"""Deliver the daily report (PushPlus: WeChat push)."""
import requests

PUSHPLUS_URL = "https://www.pushplus.plus/send"


def send_push(token, content, title="🤖 今日科研日报"):
    if not token:
        print("⚠️ No push token, skipping delivery.")
        return
    data = {"token": token, "title": title, "content": content, "template": "html"}
    try:
        response = requests.post(PUSHPLUS_URL, json=data, timeout=30)
        print(f"📨 Push status: {response.json().get('msg', 'unknown')}")
    except Exception as e:
        print(f"❌ Push failed: {e}")
