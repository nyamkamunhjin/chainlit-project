# Chainlit + Google Gemini 2.5 Chat App

Build your own AI chatbot in under 5 minutes! This project uses **Chainlit** (a Python framework for chat UIs) and **Google Gemini 2.5 Flash** (free to use).

No frontend experience needed — if you can write Python, you can do this.

---

## What You'll Get

- A beautiful chat interface running in your browser
- Streaming responses (text appears word by word, just like ChatGPT)
- Conversation memory (the bot remembers what you said earlier)
- Image upload support (drag & drop images and ask questions about them)

---

## Prerequisites

- **Python 3.9+** installed on your machine
- A **Google AI Studio** account (free)
- Basic comfort with the terminal/command line

---

## Step 1: Clone This Repo

```bash
git clone https://github.com/nyamkamunhjin/chainlit-project.git
cd chainlit-project
```

---

## Step 2: Create a Virtual Environment

It's always a good idea to use a virtual environment so your packages don't conflict with other projects.

```bash
# Create the environment
python -m venv venv

# Activate it
# On macOS / Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

You'll know it's working when you see `(venv)` at the beginning of your terminal line.

---

## Step 3: Install the Dependencies

```bash
pip install chainlit google-genai
```

That's it — just two packages!

| Package | What it does |
|---------|-------------|
| `chainlit` | Gives you a ready-made chat UI in the browser |
| `google-genai` | Official Google SDK to talk to Gemini models |

---

## Step 4: Get Your Google API Key (Free)

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the key — you'll need it in the next step

> **Tip:** The free tier gives you ~15 requests per minute with Gemini 2.5 Flash. That's plenty for learning and building prototypes!

---

## Step 5: Set Your API Key

You need to tell your app where to find the key. Pick **one** of these options:

### Option A: Environment Variable (recommended)

```bash
# macOS / Linux
export GOOGLE_API_KEY="paste-your-key-here"

# Windows (Command Prompt)
set GOOGLE_API_KEY=paste-your-key-here

# Windows (PowerShell)
$env:GOOGLE_API_KEY="paste-your-key-here"
```

### Option B: `.env` File

Create a file called `.env` in the project folder:

```
GOOGLE_API_KEY=paste-your-key-here
```

> **Important:** Never share your API key or push it to GitHub. The `.env` file is already in `.gitignore` to keep it safe.

---

## Step 6: Run the App

```bash
chainlit run app.py
```

Your terminal will show something like:

```
Your app is available at http://localhost:8000
```

Open that link in your browser — and start chatting!

---

## Step 7: Try It Out

Here are some fun things to try:

- **Ask a data question:** *"Explain the difference between L1 and L2 regularization in simple terms"*
- **Upload an image:** Drag a chart or plot into the chat and ask *"What does this chart show?"*
- **Have a conversation:** Ask a follow-up question — the bot remembers your previous messages

---

## Project Structure

```
chainlit-project/
├── app.py          # Your main application (this is where the magic happens)
├── .env            # Your API key (you create this, never commit it)
└── README.md       # You're reading this!
```

---

## How It Works (Quick Overview)

Here's what `app.py` does behind the scenes:

1. **User sends a message** — Chainlit captures it
2. **Message is added to history** — so the model knows what was said before
3. **History is sent to Gemini** — the model generates a response
4. **Response is streamed back** — you see text appear in real-time
5. **Response is saved to history** — ready for the next turn

```
You type a message
       |
       v
  [Chainlit captures it]
       |
       v
  [Sends to Gemini 2.5 Flash]
       |
       v
  [Streams response back to you]
```

---

## Customization Ideas

Once you've got it running, try these:

| What | How |
|------|-----|
| Change the model | Replace `"gemini-2.5-flash"` with `"gemini-2.5-pro"` in `app.py` |
| Adjust creativity | Change `temperature=0.7` — lower = more focused, higher = more creative |
| Change max length | Modify `max_output_tokens=8192` to control response length |
| Add a system prompt | Add a system instruction to guide the model's behavior (see below) |

### Adding a System Prompt

Want the bot to behave like a data science tutor? In `app.py`, update the config:

```python
config=types.GenerateContentConfig(
    temperature=0.7,
    max_output_tokens=8192,
    system_instruction="You are a friendly data science tutor. Explain concepts clearly with examples. Use simple language.",
)
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: No module named 'chainlit'` | Make sure your virtual environment is activated and you ran `pip install chainlit google-genai` |
| `API key not found` or `PERMISSION_DENIED` | Double-check your `GOOGLE_API_KEY` is set correctly |
| `429 Too Many Requests` | You hit the free tier rate limit — wait a minute and try again |
| Port 8000 already in use | Run with a different port: `chainlit run app.py --port 8080` |

---

## Useful Links

- [Chainlit Documentation](https://docs.chainlit.io)
- [Google AI Studio](https://aistudio.google.com)
- [Gemini API Documentation](https://ai.google.dev/docs)

---

Happy building! If you get stuck, re-read the steps or ask your new chatbot for help.
