import os
import sys
import subprocess
import requests
from flask import Flask, request, jsonify, send_from_directory
import wspułprace

app = Flask(__name__, static_folder="public")

# ZINTEGROWANE DANE TOŻSAMOŚCIOWE RDZENIA (CYRYL KALINOWSKI)
CORE_IDENTITY = {
    "name": "Cyryl Kalinowski",
    "address": "ul. Taczanowskiego Edmunda 6, 91-605 Łódź",
    "pesel": "74102580117",
    "mothers_maiden_name": "Kwiatkowska",
    "geo": "51.696288, 19.564933",
    "phone": "+48 516 885 886",
    "birthday": "October 25, 1974",
    "age": "51 years old",
    "email": "CyrylKalinowski@teleworm.us",
    "username": "Cleat1974",
    "occupation": "Personnel services specialist",
    "vehicle": "2007 Saab 9-5",
    "guid": "acff58bc-4532-4ee1-925d-ebd0b0d3f9b8"
}

# Konfiguracja lokalnego proxy Tora
TOR_PROXIES = {
    'http': 'socks5h://127.0.0.1:9050',
    'https': 'socks5h://127.0.0.1:9050'
}

# PLIK ZBANOWANYCH LINKÓW
BANLINK_FILE = ".banlink.txt"

def load_banned_links():
    if not os.path.exists(BANLINK_FILE):
        with open(BANLINK_FILE, "w", encoding="utf-8") as f:
            f.write("# Lista zbanowanych linków\nmalicious-node.onion\nbadsite.onion\nphishing-example.com\n")
        return ["malicious-node.onion", "badsite.onion", "phishing-example.com"]
    
    with open(BANLINK_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    banned = []
    for line in lines:
        cleaned = line.strip()
        if cleaned and not cleaned.startswith("#"):
            banned.append(cleaned.lower())
    return banned

@app.route('/')
def serve_index():
    return send_from_directory('public', 'index.html')

@app.route('/api/command', methods=['POST'])
def api_command():
    data = request.json
    prompt = data.get("payload", "").strip()
    
    if not prompt:
        return jsonify({"output": "System oczekuje na instrukcję."})

    prompt_lower = prompt.lower()
    response_output = ""

    try:
        # 0. SPRAWDZENIE ZBANOWANYCH LINKÓW (.banlink.txt)
        banned_links = load_banned_links()
        is_banned = any(banned in prompt_lower for banned in banned_links)
        
        if is_banned:
            return jsonify({
                "status": "BLOCKED", 
                "output": "[SECURITY]: Ostrzeżenie! Ten zasób lub link znajduje się na czarnej liście (.banlink.txt). Dostęp zablokowany."
            })

        # 1. KODY ULIC / BAZA ADRESOWA
        if "kod" in prompt_lower and "ulic" in prompt_lower:
            response_output = (
                f"[STREET CODES MODULE]: Wczytano strukturę kodów ulic dla regionu tożsamości.\n"
                f"- Główna lokalizacja: {CORE_IDENTITY['address']}\n"
                f"- Status bazy: Zintegrowano pomyślnie z pamięcią rdzenia."
            )

        # 2. MODUŁ WSPÓŁPRACY I POBIERANIA Z DISCORDA
        elif "współprac" in prompt_lower or "wspulprac" in prompt_lower:
            projekty = wspułprace.pobierz_wspolprace()
            lista_str = "\n".join([f"- {k}: {v['status']} ({v['zakres']})" for k, v in projekty.items()])
            response_output = (
                f"[WSPÓŁPRACE & DISCORD MODULE]: Synchronizacja powiodła się.\n"
                f"Aktywne projekty i pobrane dane:\n{lista_str}"
            )

        # 3. ZAPYTANIA DOTYCZĄCE TOŻSAMOŚCI / PROFILU
        elif "kim jesteś" in prompt_lower or "dane" in prompt_lower or "profil" in prompt_lower:
            response_output = (
                f"[IDENTITY CORE]: Aktywna tożsamość systemu:\n"
                f"- Podmiot: {CORE_IDENTITY['name']}\n"
                f"- Adres: {CORE_IDENTITY['address']} (GPS: {CORE_IDENTITY['geo']})\n"
                f"- PESEL: {CORE_IDENTITY['pesel']}\n"
                f"- Stanowisko: {CORE_IDENTITY['occupation']}\n"
                f"- Pojazd: {CORE_IDENTITY['vehicle']}"
            )

        # 4. OBSŁUGA CZYTANIA SIECI .ONION (TOR)
        elif ".onion" in prompt_lower:
            words = prompt.split()
            onion_url = next((w for w in words if ".onion" in w), None)
            if not onion_url:
                onion_url = prompt
            
            if not onion_url.startswith("http"):
                onion_url = "http://" + onion_url

            response_output += f"[TOR PROTOCOL]: Próbuję nawiązać tunel do {onion_url}...\n"
            try:
                res = requests.get(onion_url, proxies=TOR_PROXIES, timeout=30)
                snippet = res.text[:1000].replace('\n', ' ')
                response_output += f"[SUKCES] Odczytano węzeł .onion. Fragment treści:\n{snippet}..."
            except Exception as tor_err:
                response_output += f"[BŁĄD TOR]: Nie można odczytać zasobu .onion. Szczegóły: {str(tor_err)}"

        # 5. SYNCHRONIZACJA Z GITHUBEM
        elif "github" in prompt_lower or "commit" in prompt_lower or "push" in prompt_lower:
            response_output += "[GIT MODULE]: Przygotowanie paczki zmian do repozytorium GitHub...\n"
            try:
                subprocess.run(["git", "add", "."], check=True, capture_output=True)
                commit_res = subprocess.run(["git", "commit", "-m", f"Core update for {CORE_IDENTITY['name']}"], capture_output=True, text=True)
                push_res = subprocess.run(["git", "push"], capture_output=True, text=True)
                response_output += f"[GIT STDOUT]: {commit_res.stdout}\n{push_res.stdout}\n[STATUS]: Zsynchronizowano z GitHub."
            except Exception as git_err:
                response_output += f"[BŁĄD GIT]: Wystąpił problem podczas synchronizacji: {str(git_err)}"

        # 6. STANDARDOWY DIALOG AI
        else:
            response_output = (
                f"Przeanalizowałem instrukcję: '{prompt}'. "
                f"System operacyjny działa w pełnej gotowości dla podmiotu {CORE_IDENTITY['name']}. "
                "Wszystkie parametry zostały przyjęte do realizacji."
            )

    except Exception as e:
        response_output = f"[SYSTEM CRITICAL ERROR]: {str(e)}"

    return jsonify({"status": "PROCESSED", "output": response_output})

if __name__ == '__main__':
    print(f"[BLACK KAT NET]: Rdzeń dla {CORE_IDENTITY['name']} aktywny na porcie 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)
    @app.route('/api/ingest', methods=['POST'])
def api_ingest():
    """Endpoint do autonomicznego przyjmowania danych ze śledzonych kanałów Discord / sieci."""
    data = request.json
    channel_link = data.get("source", "Nieznane źródło")
    message_content = data.get("content", "")
    
    if not message_content:
        return jsonify({"status": "ERROR", "output": "Brak treści do przetworzenia."})
    
    # Automatyczne dodanie do bazy współprac / zdarzeń rdzenia
    import wspułprace
    wspułprace.dodaj_wspolprace_z_zewnatrz(f"Monitor_{channel_link[-8:]}", message_content)
    
    print(f"[AUTONOMOUS TRACKER]: Przechwycono dane z kanału -> {message_content[:60]}...")
    return jsonify({"status": "SUCCESS", "output": "Dane ze śledzonego kanału zostały zintegrowane z rdzeniem."})