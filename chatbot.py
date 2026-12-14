import tkinter as tk
from hugchat import hugchat
import threading
import json

# --- LOAD COOKIES ---
with open("cookies.json", "r") as f:
    cookies = json.load(f)

chatbot = hugchat.ChatBot(cookies=cookies)

# --- GUI ---
def start_chat_gui():
    root = tk.Tk()
    root.title("🎬 MovieMate AI")
    root.geometry("400x700")
    root.configure(bg="#121212")

    main_frame = tk.Frame(root, bg="#121212")
    main_frame.pack(fill=tk.BOTH, expand=True)

    canvas = tk.Canvas(main_frame, bg="#121212", highlightthickness=0)
    scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#121212")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.grid(row=0, column=0, sticky="nsew")
    scrollbar.grid(row=0, column=1, sticky="ns")

    main_frame.rowconfigure(0, weight=1)
    main_frame.columnconfigure(0, weight=1)

    input_frame = tk.Frame(root, bg="#1f1f1f", pady=10)
    input_frame.pack(fill=tk.X, side=tk.BOTTOM)

    user_input = tk.Entry(input_frame, font=("Helvetica", 11), bg="#2c2c2c", fg="white", insertbackground="white", relief=tk.FLAT)
    user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 10), ipady=8)
    user_input.focus()

    conversation_history = []

    def create_bubble(message, sender):
        bubble_container = tk.Frame(scrollable_frame, bg="#121212")
        bubble_container.pack(anchor='e' if sender == 'user' else 'w', fill='x', padx=10, pady=5)

        text_bg = "#3f51b5" if sender == 'user' else "#2c2c2c"
        text_fg = "#ffffff"

        bubble = tk.Label(
            bubble_container,
            text=message,
            bg=text_bg,
            fg=text_fg,
            font=("Segoe UI Emoji", 10),
            wraplength=260,
            justify='left',
            padx=10,
            pady=8
        )
        bubble.pack(anchor='e' if sender == 'user' else 'w')
        root.after(100, lambda: canvas.yview_moveto(1.0))

    def get_bot_response(user_msg):
        def update_chat(response_text):
            create_bubble(response_text, 'bot')
            conversation_history.append(f"Bot: {response_text}")

        conversation_history.append(f"User: {user_msg}")
        context = "\n".join(conversation_history)

        try:
            response = chatbot.chat(
                f"You are a movie recommendation assistant with a mood filter. Help the user find a movie based on their mood.\n{context}"
            )
            root.after(0, update_chat, response)
        except Exception as e:
            root.after(0, update_chat, f"[Error]: {str(e)}")

    def send_message():
        message = user_input.get().strip()
        if message:
            create_bubble(message, 'user')
            user_input.delete(0, tk.END)
            threading.Thread(target=get_bot_response, args=(message,), daemon=True).start()

    send_button = tk.Button(input_frame, text="Send", font=("Helvetica", 10), command=send_message, bg="#3f51b5", fg="white", relief=tk.FLAT)
    send_button.pack(side=tk.RIGHT, padx=(0, 10))

    root.bind('<Return>', lambda event: (send_message(), "break"))

    create_bubble("🍿 Welcome to MovieMate AI - Your Personal Movie Butler!", "bot")

    root.mainloop()


if __name__ == "__main__":
    start_chat_gui()
