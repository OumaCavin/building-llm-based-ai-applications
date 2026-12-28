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

## The live deployments

Four of the applications are deployed and running:

| App | Live at |
|---|---|
| `digital_twin_app.py` | https://llm-based-ai-application.streamlit.app/ |
| `calculator_app.py` | https://llm-based-ai-calculator.streamlit.app/ |
| `dashboard_app.py` | https://llm-based-ai-dashboard.streamlit.app/ |
| `chat_app.py` | https://llm-based-ai-chat.streamlit.app/ |

Each one is served from the file that is in this repository, so the
interface in the browser is the interface the notebook produces.

## Run a Streamlit app

```bash
pip install streamlit
streamlit run apps/digital_twin_app.py
```

Or from the repository, which also installs the shared package:

```bash
./scripts/setup.sh
./scripts/run_local.sh                      # the digital twin on port 8501
./scripts/run_local.sh apps/chat_app.py 8502
```

Or in a container, with every application at once:

```bash
docker compose up --build                   # 8501, 8502 and 5000
```

The screenshots in `../docs/screenshots.md` were captured from these exact
applications by `../tools/capture_screenshots.py`.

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
