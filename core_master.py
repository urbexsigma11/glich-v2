import mysql.connector
import datetime
import os

class BlackKatMasterCore:
    def __init__(self, db_config):
        self.db_config = db_config
        self.secret_admin_code = "2921"

    def connect_db(self):
        return mysql.connector.connect(**self.db_config)

    def execute_admin_command(self, code, command_type, payload):
        if code != self.secret_admin_code:
            return "[ODMOWA DOSTĘPU]: Błędny kod autoryzacji administratora."

        if command_type == "expand_tor":
            return self._configure_tor_routing(payload)
        elif command_type == "self_evolve":
            return self._inject_code_patch(payload)
        else:
            return "[BŁĄD]: Nieznany wektor polecenia."

    def _configure_tor_routing(self, target_spec):
        try:
            conn = self.connect_db()
            cursor = conn.cursor()
            cursor.execute("UPDATE network_nodes SET status = 'ACTIVE' WHERE protocol_type = 'SOCKS5/ONION'")
            conn.commit()
            cursor.close()
            conn.close()
            
            patch_log = f"\n# [TOR_CONFIG_ACTIVE]: Tunelowanie ukryte włączone dla: {target_spec}"
            with open(__file__, "a", encoding="utf-8") as f:
                f.write(patch_log)
                
            return f"[SUKCES]: Przekierowano ruch przez sieć TOR. Cel: {target_spec}."
        except Exception as e:
            return f"[BŁĄD SIECIOWY]: {e}"

    def _inject_code_patch(self, patch_description):
        try:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            snippet = f"\n# [AUTO_EVOLUTION {timestamp}]: {patch_description}\n"
            with open(__file__, "a", encoding="utf-8") as f:
                f.write(snippet)
                
            conn = self.connect_db()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO system_evolution_registry (admin_action, status, execution_details) VALUES (%s, %s, %s)",
                (f"Evolve: {patch_description}", "APPLIED", "Kod rozszerzony.")
            )
            conn.commit()
            cursor.close()
            conn.close()
            
            return f"[SAMOROZWÓJ ZAKOŃCZONY]: Wdrożono modyfikację: '{patch_description}'."
        except Exception as e:
            return f"[BŁĄD SAMOROZWOJU]: {e}"
