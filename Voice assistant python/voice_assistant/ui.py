import tkinter as tk
from tkinter import ttk

from .assistant import VoiceAssistant


class VoiceAssistantGUI:
    """Modern Tkinter desktop GUI for the voice assistant."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Voice Assistant")
        self.root.geometry("980x660")
        self.root.minsize(900, 580)
        self.root.configure(bg="#0f172a")

        self.assistant = VoiceAssistant()
        self._build_ui()

    def _build_ui(self) -> None:
        title = tk.Label(
            self.root,
            text="Voice Assistant Desktop App",
            fg="#e2e8f0",
            bg="#0f172a",
            font=("Segoe UI", 20, "bold"),
        )
        title.pack(pady=(18, 4))

        subtitle = tk.Label(
            self.root,
            text="Speak naturally or type a command to interact.",
            fg="#cbd5e1",
            bg="#0f172a",
            font=("Segoe UI", 11),
        )
        subtitle.pack()

        card = tk.Frame(self.root, bg="#111827", bd=1, relief="ridge")
        card.pack(fill="both", expand=True, padx=18, pady=14)

        left = tk.Frame(card, bg="#111827")
        left.pack(side="left", fill="y", padx=14, pady=14)

        control_label = tk.Label(left, text="Controls", fg="#f8fafc", bg="#111827", font=("Segoe UI", 13, "bold"))
        control_label.pack(anchor="w")

        self.command_entry = tk.Entry(left, width=42, font=("Segoe UI", 12), bd=1)
        self.command_entry.pack(pady=(8, 8), fill="x")
        self.command_entry.bind("<Return>", self.handle_submit)

        button_frame = tk.Frame(left, bg="#111827")
        button_frame.pack(fill="x", pady=(4, 10))

        self.ask_btn = ttk.Button(button_frame, text="Run Command", command=self.handle_submit)
        self.ask_btn.pack(side="left", padx=(0, 8))

        self.listen_btn = ttk.Button(button_frame, text="Listen", command=self.listen_and_process)
        self.listen_btn.pack(side="left")

        self.status_label = tk.Label(left, text="Ready", fg="#86efac", bg="#111827", font=("Segoe UI", 10, "bold"))
        self.status_label.pack(anchor="w", pady=(8, 0))

        tip = tk.Label(
            left,
            text="Try: open google, tell me a joke, what time is it, search google python.",
            fg="#cbd5e1",
            bg="#111827",
            justify="left",
            wraplength=340,
            font=("Segoe UI", 10),
        )
        tip.pack(anchor="w", pady=(8, 0))

        right = tk.Frame(card, bg="#111827")
        right.pack(side="left", fill="both", expand=True, padx=(0, 14), pady=14)

        hist_label = tk.Label(right, text="Live Conversation History", fg="#f8fafc", bg="#111827", font=("Segoe UI", 13, "bold"))
        hist_label.pack(anchor="w")

        self.history = tk.Text(right, bg="#0b1220", fg="#e5eefb", wrap="word", font=("Segoe UI", 11), height=22)
        self.history.pack(fill="both", expand=True, pady=(8, 0))
        self.history.insert("end", "Assistant: " + self.assistant.greet() + "\n")
        self.history.config(state="disabled")

    def append_history(self, speaker: str, text: str) -> None:
        self.history.config(state="normal")
        self.history.insert("end", f"{speaker}: {text}\n")
        self.history.see("end")
        self.history.config(state="disabled")

    def handle_submit(self, event=None) -> None:
        command = self.command_entry.get().strip()
        if not command:
            self.status_label.config(text="Please type a command first.", fg="#fca5a5")
            return

        self.status_label.config(text="Processing...", fg="#facc15")
        self.command_entry.delete(0, tk.END)
        self.process_command(command)

    def listen_and_process(self) -> None:
        self.status_label.config(text="Listening...", fg="#facc15")
        self.root.update_idletasks()
        try:
            voice_text = self.assistant.listen()
            if voice_text:
                self.append_history("You", voice_text)
                response = self.assistant.handle_command(voice_text)
                self.append_history("Assistant", response)
                self.assistant.speak(response)
                self.status_label.config(text="Done", fg="#86efac")
            else:
                self.status_label.config(text="No speech detected.", fg="#fca5a5")
        except Exception as exc:
            self.status_label.config(text=f"Error: {exc}", fg="#fca5a5")

    def process_command(self, command: str) -> None:
        try:
            self.append_history("You", command)
            response = self.assistant.handle_command(command)
            self.append_history("Assistant", response)
            self.status_label.config(text="Done", fg="#86efac")
            self.assistant.speak(response)
            if "Goodbye" in response:
                self.root.after(1200, self.root.destroy)
        except Exception as exc:
            self.status_label.config(text=f"Error: {exc}", fg="#fca5a5")


def launch_app() -> None:
    root = tk.Tk()
    VoiceAssistantGUI(root)
    root.mainloop()
