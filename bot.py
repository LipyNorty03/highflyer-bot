import requests
import time

TOKEN = "8650775811:AAEJ6jbFjdy5CkeIDDA9uE-Nn49mowg9CVo"
CHAT_ID = "7935498025"

def enviar_mensagem(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": msg
    }
    requests.post(url, data=data)

while True:
    enviar_mensagem("Bot ativo e funcionando 🚀")
    time.sleep(60)