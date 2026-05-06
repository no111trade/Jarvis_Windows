import speech_recognition as sr
import pyttsx3
import ollama
import datetime
import time
import os
import webbrowser
import requests
import re
import feedparser
from bs4 import BeautifulSoup

WAKE_WORD = "jarvis"
MODEL_AI = "llama3.2:1b"

tts_engine = pyttsx3.init()
tts_engine.setProperty('rate', 165)

def spune(text):
    print(f"\n🤖 JARVIS: {text}")
    tts_engine.say(text)
    tts_engine.runAndWait()

def asculta_comanda():
    rec = sr.Recognizer()
    with sr.Microphone() as sursa:
        print("\n🎤 Ascult...")
        try:
            audio = rec.listen(sursa, timeout=5)
            text = rec.recognize_google(audio, language="ro-RO")
            print(f"👤 Tu: {text}")
            return text.lower()
        except:
            return ""

def asculta_wake_word():
    rec = sr.Recognizer()
    with sr.Microphone() as sursa:
        print("\n💤 JARVIS doarme... Spune 'jarvis'", end="\r")
        try:
            audio = rec.listen(sursa, timeout=1)
            text = rec.recognize_google(audio, language="ro-RO")
            if "jarvis" in text.lower():
                return True
        except:
            pass
        return False

def pret_bitcoin():
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
        data = requests.get(url).json()
        return f"Prețul Bitcoin este {data['price']} dolari"
    except:
        return "Nu am putut obține prețul"

print("\n" + "="*50)
print("🔥 JARVIS a pornit!")
print("📢 Spune 'jarvis' pentru a mă trezi")
print("="*50 + "\n")

spune("JARVIS activ. Spune jarvis.")

while True:
    if asculta_wake_word():
        spune("Cu ce te pot ajuta?")
        comanda = asculta_comanda()
        
        if "bitcoin" in comanda:
            spune(pret_bitcoin())
        elif "opreste" in comanda:
            spune("La revedere!")
            break
        else:
            spune(f"Am înțeles: {comanda}")
    
    time.sleep(0.1)