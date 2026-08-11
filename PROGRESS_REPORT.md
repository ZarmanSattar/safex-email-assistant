# Progress Report - AI Email Assistant Prototype

**Project:** SafeX Solutions - Business Automation Research
**Group:** 61
**Module:** Week 2, individual contribution (building on Week 1 group work)
**Status:** Working prototype, tested, ready for demo

## 1. What was built

An AI Email Assistant prototype that takes a raw customer support email and returns:

1. A detected category - billing, refund, technical support, complaint, or general inquiry.
2. A short, polite suggested reply appropriate to that category.

The prototype is delivered in three usable forms:

- A reusable Python module (`email_assistant.py`) holding all core logic.
- A Flask REST API (`app.py`) exposing `POST /draft-reply`.
- Two demos - a CLI script (`sample_run.py`) and a Jupyter notebook
  (`email_assistant_demo.ipynb`) - both running the same five sample emails.

## 2. Architecture

```
Customer email text
        |
        v
 detect_category()        keyword matching over five category keyword sets
        |
        v
 GROQ_API_KEY set? --yes--> Groq LLaMA 3.3 70B drafts a reply using a
        |                   category-specific prompt template
        | no
        v
 offline template reply for the detected category
        |
        v
 {category, reply, mode} returned to the caller (CLI, notebook, or Flask API)
```

Two design decisions worth noting:

**Category detection is keyword-based.** It is deterministic, costs nothing, needs no
network, and is accurate enough at Week 2 prototype scope. A trained intent classifier
is the natural next iteration.

**The LLM call has an offline fallback.** If `GROQ_API_KEY` is not set, or if the API call
fails at runtime, the module returns a built-in template reply instead of raising. Every
response reports which path was used through a `mode` field with one of three values:
`llm`, `mock`, or `mock_fallback`. This means the demo always produces output, including
on a machine with no API key and no internet.

The API key is read from the environment. A local `.env` file is loaded automatically when
`python-dotenv` is installed. The `.env` file is excluded from version control.

## 3. How to run

```
pip install -r requirements.txt
```

Optionally set a key to enable live LLM replies instead of offline templates - either
export `GROQ_API_KEY`, or put `GROQ_API_KEY=your_key_here` in a local `.env` file.

CLI demo - prints all five sample emails with their categories and replies:

```
python sample_run.py
```

Flask API - starts on port 5000:

```
python app.py
```

```
curl -X POST http://localhost:5000/draft-reply \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"My app keeps crashing when I log in.\"}"
```

Notebook demo:

```
jupyter notebook email_assistant_demo.ipynb
```

## 4. Current status

| Item | Status |
|---|---|
| Category detection across all five categories | Working, verified on the five sample emails |
| Offline template reply generation | Working |
| Groq LLM reply generation | Implemented; falls back to templates when no key is set |
| Flask API (`POST /draft-reply`, `GET /health`) | Working, including input validation |
| CLI demo + saved sample output | Working, output matches `sample_output.txt` |
| Notebook demo | Working, all code cells verified |

Testing performed: `sample_run.py` was run end-to-end and its output matched the saved
`sample_output.txt` for all five samples; all notebook code cells were executed in order
without error; the Flask app was started and both endpoints exercised, including the
empty-email error path.

The LLM path has not been exercised against the live Groq API in this environment because
no API key was configured here; the fallback path it depends on is verified.

## 5. Known limitations

- Keyword matching evaluates categories in a fixed order, so an email mentioning several
  topics is assigned the first matching category rather than the most prominent one.
- No customer data is stored; the module is stateless per request.
- WhatsApp/Twilio integration was deliberately left out - this module's use case is email,
  and chat channels are covered by other group members' modules.
