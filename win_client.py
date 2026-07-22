import tkinter as tk
from tkinter import scrolledtext, messagebox
import requests

class WindowsControlNode:
    def __init__(self, root):
        self.root = root
        self.root.title("Black Kat Core // Windows 10 Pro Client")
        self.root.geometry("650\\n450")
        self.root.configure(bg="#0b0c10")

        # Nagłówek
        title_label = tk.Label(root, text="BLACK KAT TERMINAL [WIN 10 PRO]", fg="#66fcf1", bg="#0b0c10", font=("Courier", 12, "bold"))
        title_label.pack(pady=10)

        # Konsola wyjściowa
        self.output_area = scrolledtext.ScrolledText(root, bg="#050507", fg="#00ff66", insertbackground="white", font=("Courier", 10))
        self.output_area.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        # Panel sterowania (Kod admina + Akcja + Payload)
        frame_controls = tk.Frame(root, bg="#0b0c10")
        frame_controls.pack(padx=10, pady=10, fill=tk.X)

        tk.Label(frame_controls, text="Kod:", fg="#c5c6c7", bg="#0b0c10").pack(side=tk.LEFT)
        self.code_entry = tk.Entry(frame_controls, width=8, bg="#1f2833", fg="white", insertbackground="white")
        self.code_entry.insert(0, "2921")
        self.code_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(frame_controls, text="Akcja:", fg="#c5c6c7", bg="#0b0c10").pack(side=tk.LEFT)
        self.action_entry = tk.Entry(frame_controls, width=15, bg="#1f2833", fg="white", insertbackground="white")
        self.action_entry.insert(0, "self_evolve")
        self.action_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(frame_controls, text="Payload:", fg="#c5c6c7", bg="#0b0c10").pack(side=tk.LEFT)
        self.payload_entry = tk.Entry(frame_controls, width=20, bg="#1f2833", fg="white", insertbackground="white")
        self.payload_entry.insert(0, "Optymalizacja pamięci VRAM")
        self.payload_entry.pack(side=tk.LEFT, padx=5)

        send_btn = tk.Button(frame_controls, text="WYŚLIJ", bg="#45a29e", fg="#0b0c10", command=self.send_command, font=("Courier", 9, "bold"))
        send_btn.pack(side=tk.RIGHT, padx=5)

    def send_command(self):
        code = self.code_entry.get()
        action = self.action_entry.get()
        payload = self.payload_entry.get()

        try:
            response = requests.post("http://localhost:5000/api/command", json={
                "code": code,
                "action": action,
                "payload": payload
            })
            data = response.json()
            self.output_area.insert(tk.END, f"\\n> [WIN_CLIENT]: {data['output']}\\n")
            self.output_area.see(tk.END)
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie można połączyć się z serwerem rdzenia: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WindowsControlNode(root)
    root.mainloop()