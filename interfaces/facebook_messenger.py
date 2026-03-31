from fastapi import APIRouter, Request
from fastapi.responses import PlainTextResponse
from core.chatbot import pipeline
import os
import requests
from speech.speech_to_text import transcribe_audio

router = APIRouter()

VERIFY_TOKEN = "verify_token_123"

# ----------------------------------
# FACEBOOK / INSTAGRAM WEBHOOK VERIFICATION
# ----------------------------------

@router.get("/webhook")
async def verify_webhook(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return PlainTextResponse(content=challenge)

    return PlainTextResponse(content="Verification failed", status_code=403)


# ----------------------------------
# RECEIVE MESSAGES FROM MESSENGER + INSTAGRAM
# ----------------------------------

@router.post("/webhook")
async def receive_message(request: Request):
    data = await request.json()
    print("Webhook Event:", data)

    platform = data.get("object") 

    if platform in ["page", "instagram"]:
        for entry in data.get("entry", []):
            
            # Fix 1: Instagram DMs often come through the 'messaging' key 
            # just like Facebook, so we check that first.
            if "messaging" in entry:
                events = entry["messaging"]
                current_platform = "instagram" if platform == "instagram" else "facebook"

            # Instagram Comments or other changes use 'changes'
            elif "changes" in entry:
                events = [entry["changes"][0]["value"]]
                current_platform = "instagram"
            else:
                continue

            for event in events:
                sender_id = event.get("sender", {}).get("id")

                if "message" in event:
                    if event["message"].get("is_echo"):
                        continue
                    # TEXT MESSAGE
                    if "text" in event["message"]:
                        user_message = event["message"]["text"]
                        print(f"User text ({current_platform}):", user_message)

                        answer = pipeline.ask(user_message)
                        send_message(sender_id, answer, platform=current_platform)

                    # VOICE MESSAGE
                    elif "attachments" in event["message"]:
                        for attachment in event["message"]["attachments"]:
                            if attachment["type"] in ["audio", "file"]:
                                audio_url = attachment["payload"]["url"]
                                audio_file = "voice_message.ogg"

                                r = requests.get(audio_url)
                                with open(audio_file, "wb") as f:
                                    f.write(r.content)

                                user_message = transcribe_audio(audio_file)
                                answer = pipeline.ask(user_message)
                                
                                send_message(sender_id, answer, platform=current_platform)

    return {"status": "ok"}

# ----------------------------------
# SEND MESSAGE BACK TO USER
# ----------------------------------

"""def send_message(recipient_id, text, platform="facebook"):
    # Choose the right token and URL based on the platform
    if platform == "instagram":
        token = os.getenv("IG_ACCESS_TOKEN")
        # Fix 2: Instagram API requires the Business ID in the URL path
        insta_id = os.getenv("INSTAGRAM_BUSINESS_ID")
        url = f"https://graph.facebook.com/v21.0/{insta_id}/messages?access_token={token}"
    else:
        token = os.getenv("FB_PAGE_ACCESS_TOKEN")
        # Facebook allows the '/me/' shortcut
        url = f"https://graph.facebook.com/v21.0/me/messages?access_token={token}"

    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }

    response = requests.post(url, json=payload)
    print(f"Platform: {platform} | Status: {response.status_code} | Response: {response.text}")"""


def send_message(recipient_id, text, platform="facebook"):
    # 1. Get tokens and IDs from environment
    ig_token = os.getenv("IG_ACCESS_TOKEN")
    fb_token = os.getenv("FB_PAGE_ACCESS_TOKEN")
    insta_id = os.getenv("INSTAGRAM_BUSINESS_ID")

    # 2. Setup Platform-Specific URL and Token
    if platform == "instagram" and len(text) > 1000:
        print(f"Trimming message for instagram: {len(text)} chars")
        text = text[:995]  # Instagram has a 1000 character limit for messages
        # Use the specific Instagram Business ID path
        url = f"https://graph.facebook.com/v21.0/{insta_id}/messages"
        token = ig_token
    else:
        # Facebook is more flexible with the /me/ path
        url = f"https://graph.facebook.com/v21.0/me/messages"
        token = fb_token

    # 3. Construct Payload
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }

    # 4. Use Headers for the Token (More secure and reliable)
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Platform: {platform} | Status: {response.status_code} | Response: {response.text}")
    except Exception as e:
        print(f"Failed to send {platform} message: {e}")