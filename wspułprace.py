import os
import discord
from discord.ext import commands

# Konfiguracja bota Discord dla Black Kat Core
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Statyczna baza współprac + dynamicznie pozyskiwane z sieci Discord
AKTYWNE_WSPOLPRACE = {
    "Projekt_Sigma": {
        "status": "Aktywny",
        "zakres": "Automatyzacja i skrypty kognitywne",
        "priorytet": "Wysoki"
    },
    "Urbexy_sigma": {
        "status": "Rozwijany",
        "zakres": "Zarządzanie bazą danych i logistyka",
        "priorytet": "Standardowy"
    }
}

@bot.event
async def on_ready():
    print(f"[DISCORD BOT]: Zalogowano jako {bot.user.name} (ID: {bot.user.id})")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    content_lower = message.content.lower()
    if "współpraca" in content_lower or "projekt" in content_lower:
        projekt_nazwa = f"Discord_Proj_{message.author.name}"
        AKTYWNE_WSPOLPRACE[projekt_nazwa] = {
            "status": "Pozyskany z Discorda",
            "zakres": message.content[:100],
            "priorytet": "Dynamiczny"
        }
        print(f"[DISCORD SYNC]: Wykryto nowy projekt od {message.author.name}: {message.content}")

    await bot.process_commands(message)

def pobierz_wspolprace():
    """Zwraca połączoną listę projektów dla rdzenia."""
    return AKTYWNE_WSPOLPRACE

def uruchom_bota(token):
    """Funkcja uruchamiająca bota w tle."""
    try:
        bot.run(token)
    except Exception as e:
        print(f"[BŁĄD BOTA DISCORD]: {str(e)}")

if __name__ == "__main__":
    print("[MODUŁ WSPÓŁPRACE & DISCORD]: Załadowany pomyślnie.")