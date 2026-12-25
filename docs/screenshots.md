# Screenshots

Every image on this page was captured from the running application by
`tools/capture_screenshots.py`, which starts each application on a free port,
drives it with a real browser and photographs it. Nothing here is a drawing
of what the application is supposed to look like.

Refresh them with:

```bash
python tools/capture_screenshots.py          # all of them
python tools/capture_screenshots.py todo     # one of them
```

The images live in `docs/screenshots/` and are committed to the repository,
so the README shows the application without anyone having to run it.

## Calculator

![The calculator application with the result of a multiplication](screenshots/calculator.png)

Two numbers, an operation and a button. Dividing by zero is reported in the
interface rather than raised as an exception.

## Todo list

![The todo application with one task on the list](screenshots/todo.png)

The list survives a rerun because it lives in the session state, which is
the point of the exercise.

## Chat

![The chat application with one exchange](screenshots/chat.png)

Each message carries a timestamp and the history is cleared from the
sidebar.

## Dashboard

![The dashboard application with three metrics and three tabs](screenshots/dashboard.png)

Three metrics, three tabs, a sidebar of filters and an expander for the
details behind the numbers.

## Digital twin

![The digital twin application answering a question about RAG](screenshots/digital_twin.png)

The capstone. Retrieval grounds the answer, the agent may call a tool, and
the guardrails screen the question on the way in and the answer on the way
out. The sidebar holds the profile, the settings and the statistics.

## Digital twin calling a tool

![The digital twin application answering an arithmetic question](screenshots/digital_twin_tool.png)

The same application, asked a question that needs a calculation. The agent
calls the calculator tool and the twin answers with the result.

## How the capture works

| Step | What happens |
|---|---|
| 1 | a port is chosen and the application is started with `streamlit run` |
| 2 | the browser waits for the application to finish its first run |
| 3 | the scenario fills in the widgets and presses the button |
| 4 | the page is photographed at 1440 by 900 pixels |
| 5 | the image is written to `docs/screenshots/` |

The scenarios live in `tools/capture_screenshots.py`, so a change in the
interface is followed by one command that refreshes every image.
