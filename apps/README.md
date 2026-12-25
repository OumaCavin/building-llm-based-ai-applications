# Apps

The applications that the Week 4 exercises build. Each file is written by a
notebook cell, so running the notebooks regenerates them exactly.

| App | Built in | What it shows |
| --- | --- | --- |
| `calculator_app.py` | Week 4.1, exercise 1 | Widgets, a button and error handling |
| `todo_app.py` | Week 4.1, exercise 2 | Session state that survives a rerun |
| `chat_app.py` | Week 4.1, exercise 3 | Chat history, timestamps and a sidebar |
| `dashboard_app.py` | Week 4.1, exercise 4 | Columns, tabs, expanders and filters |
| `digital_twin_app.py` | Week 4.1, exercise 5 | The capstone: retrieval, tools and guardrails behind one interface |
| `whatsapp_bot.py` | Week 4.4, exercises 2 and 3 | The same twin as a WhatsApp bot |

## Run a Streamlit app

```bash
pip install streamlit
streamlit run apps/digital_twin_app.py
```

## Run the WhatsApp bot

```bash
pip install flask twilio python-dotenv
cp deploy/.env.example .env
python apps/whatsapp_bot.py
```

Then expose it with a tunnel and point the Twilio webhook at it:

```bash
ngrok http 5000
```

The full walkthrough is in `deploy/WHATSAPP_DEPLOYMENT.md`.

## The model key

The apps read `GROQ_API_KEY` from the environment. With a key they use the
live model; without one they fall back to the deterministic offline engine
in `src/llm_twin`, so every app still runs, still answers and still shows
its sources.
