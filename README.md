# 🎬 MovieMate AI

**Your personal movie butler.** MovieMate AI is a desktop chatbot that recommends movies based on how you're feeling. Tell it your mood ("I'm tired and want something light", "I need a good cry", "something that'll keep me on the edge of my seat") and it suggests films to match, then keeps the conversation going as you narrow things down.

It's built with Python's Tkinter for the interface and uses [HuggingChat](https://huggingface.co/chat) (Hugging Face's chat service) as the AI behind the recommendations.

---

## ✨ Features

- **Mood-based recommendations:** Describe your mood in plain language and get movie suggestions that fit it.
- **Conversational memory:** The bot remembers what you've said earlier in the chat, so you can follow up with "something older" or "not a horror one".
- **Chat-bubble interface:** A clean dark-themed window with your messages on the right and the bot's replies on the left.
- **Responsive UI:** Replies are fetched on a background thread, so the window stays usable while the AI is thinking.
- **Keyboard friendly:** Press **Enter** to send.

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| GUI | Tkinter |
| AI model | HuggingChat, via the [`hugchat`](https://github.com/Soulter/hugging-chat-api) library |
| Concurrency | Python `threading` |
| Config | JSON (`cookies.json`) |

---

## 📁 Project Structure

```
MovieMate-AI/
├── chatbot.py      # Main app: Tkinter GUI + HuggingChat integration
├── cookies.json    # Your HuggingChat session cookie (keep private, not committed)
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or later
- A free [Hugging Face](https://huggingface.co/join) account
- Tkinter (bundled with Python on Windows and macOS; on Linux, install it with `sudo apt install python3-tk`)

### 1. Clone the repository

```bash
git clone https://github.com/Lahari1005/MovieMate-AI.git
cd MovieMate-AI
```

### 2. Install dependencies

```bash
pip install hugchat
```

### 3. Add your HuggingChat cookie

MovieMate AI signs in to HuggingChat with your browser session cookie.

1. Log in at [huggingface.co/chat](https://huggingface.co/chat).
2. Open your browser's Developer Tools (`F12`) and go to **Application → Cookies → https://huggingface.co** (on Firefox: **Storage → Cookies**).
3. Copy the value of the `hf-chat` cookie.
4. Create a file named `cookies.json` in the project folder:

```json
{
  "hf-chat": "paste-your-cookie-value-here"
}
```

> ⚠️ **Keep this file private.** The cookie gives access to your HuggingChat account. Never commit it to GitHub. It's listed in `.gitignore` for that reason.

### 4. Run the app

```bash
python chatbot.py
```

---

## 💬 Example

```
🍿 Welcome to MovieMate AI - Your Personal Movie Butler!

You: I had a long week and just want something feel-good
Bot: Sounds like you need a comfort watch! Try "Paddington 2"...

You: Something a bit more grown-up?
Bot: Then you might enjoy "The Secret Life of Walter Mitty"...
```

*(Replies vary, since they're generated live by the AI.)*

---

## ⚙️ How It Works

1. You type a message and hit **Send** (or **Enter**).
2. Your message is added to the conversation history.
3. A background thread sends the history to HuggingChat, along with an instruction telling the AI to act as a mood-based movie recommendation assistant.
4. When the reply arrives, it's shown as a new chat bubble and added to the history for the next turn.

---

## 🔧 Troubleshooting

| Problem | Fix |
|---|---|
| `FileNotFoundError: cookies.json` | Create `cookies.json` in the same folder as `chatbot.py` (see step 3). |
| Login or authentication errors | Your cookie has probably expired. Log in to HuggingChat again and copy a fresh `hf-chat` value. |
| `ModuleNotFoundError: tkinter` | On Linux, run `sudo apt install python3-tk`. |
| Replies suddenly stop working | `hugchat` is an unofficial library, and changes to the HuggingChat website can break it. Upgrade it with `pip install -U hugchat`. |

---

## 🗺️ Future Improvements

- Switch to the official Hugging Face Inference API with an access token instead of a browser cookie
- Show movie posters, ratings and trailers using a movie database such as TMDB
- Add quick mood buttons (😊 Happy, 😢 Sad, 😱 Thrilled, 💕 Romantic)
- Save favourite recommendations to a watchlist

---

## 👩‍💻 Author

**Lahari Shyam M**
[GitHub](https://github.com/Lahari1005)

---

## ⚠️ Disclaimer

This project uses [`hugchat`](https://github.com/Soulter/hugging-chat-api), an unofficial, community-maintained library. It is not affiliated with or endorsed by Hugging Face. Use it in line with Hugging Face's terms of service.
