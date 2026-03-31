import os
import requests
from fastapi import APIRouter, Request, Query, Response
from core.chatbot import pipeline
from speech.speech_to_text import transcribe_audio 

router = APIRouter()

def download_whatsapp_media(media_id):
    # Using the token that works for your other bots
    token = os.getenv('') 
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        # Step 1: Get the actual file URL from Meta
        res = requests.get(f"https://graph.facebook.com/v21.0/{media_id}", headers=headers)
        if res.status_code != 200:
            print(f"❌ Failed to get Media URL: {res.status_code} - {res.text}")
            return None
            
        download_url = res.json().get("url")
        if not download_url:
            return None
        
        # Step 2: Download the binary content
        # We use stream=True to ensure the file is written correctly
        audio_res = requests.get(download_url, headers=headers, stream=True)
        
        if audio_res.status_code == 200:
            file_path = f"whatsapp_voice_{media_id}.ogg"
            with open(file_path, "wb") as f:
                for chunk in audio_res.iter_content(chunk_size=1024):
                    if chunk:
                        f.write(chunk)
            
            # Step 3: Check if the file is actually valid (not 0 bytes)
            if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
                print(f"✅ Audio downloaded: {os.path.getsize(file_path)} bytes")
                return file_path
            else:
                print("❌ Downloaded file is empty (0 bytes). Check token permissions.")
                return None
        else:
            print(f"❌ Binary download failed: {audio_res.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Download Exception: {e}")
        return None

@router.get("/whatsapp")
async def verify_whatsapp(
    mode: str = Query(None, alias="hub.mode"),
    token: str = Query(None, alias="hub.verify_token"),
    challenge: str = Query(None, alias="hub.challenge")
):
    if mode == "subscribe" and token == os.getenv("VERIFY_TOKEN"):
        return Response(content=challenge, media_type="text/plain")
    return Response(content="Verification failed", status_code=403)

@router.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    data = await request.json()
    
    try:
        if data.get('entry') and data['entry'][0].get('changes'):
            value = data['entry'][0]['changes'][0].get('value', {})
            
            if 'messages' in value:
                message = value['messages'][0]
                from_number = message['from']
                msg_type = message.get('type')

                user_text = ""

                # --- 1. HANDLE TEXT ---
                if msg_type == 'text':
                    user_text = message['text']['body']

                # --- 2. HANDLE VOICE/AUDIO ---
                elif msg_type in ['audio', 'voice']:
                    # WhatsApp sometimes puts it in 'voice', sometimes 'audio'
                    media_data = message.get('voice') or message.get('audio')
                    if media_data:
                        media_id = media_data.get('id')
                        print(f"🎤 Processing WhatsApp Voice: {media_id}")
                        
                        audio_path = download_whatsapp_media(media_id)
                        if audio_path:
                            user_text = transcribe_audio(audio_path)
                            print(f"🗣️ Transcribed: {user_text}")
                            if os.path.exists(audio_path):
                                os.remove(audio_path) 
                
                # --- 3. GET RAG RESPONSE ---
                if user_text:
                    print(f"Final User Message: {user_text}")
                    ai_response = pipeline.ask(user_text)
                    send_whatsapp_message(from_number, ai_response)
                
    except Exception as e:
        print(f"❌ WhatsApp Webhook Error: {e}")
        
    return {"status": "success"}

def send_whatsapp_message(to_number, text):
    url = f"https://graph.facebook.com/v21.0/{os.getenv('WHATSAPP_PHONE_ID')}/messages"
    # Using the consistent working token
    headers = {
        "Authorization": f"Bearer {os.getenv('WHATSAPP_TOKEN')}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": text}
    }
    requests.post(url, json=payload, headers=headers)