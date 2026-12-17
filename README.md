# Task 4: Tool-Using AI Agent

An AI agent built with Python, Streamlit and Google's Gemini API. You type an instruction, the agent decides which tools it needs, runs them step by step, and shows you everything it did.

## What is an "agent"?

A normal chatbot only replies with text. An agent can also **use tools** (small Python functions) to get real information, such as today's date or the contents of a file.

## Features

- Chooses tools on its own and can chain several in one request
- Shows each step with its inputs and outputs
- Lets you upload PDF and TXT files
- Summarizes documents and extracts people, organizations, dates, amounts and action items
- Stops after 8 steps, so it cannot loop forever
- Returns tool errors to the model so it can try again or explain the problem

## How it works

1. You type an instruction.
2. The agent sends it to Gemini, along with the list of available tools.
3. Gemini asks for a tool.
4. The Python code runs that tool and sends the result back to Gemini.
5. Steps 3 and 4 repeat until Gemini has a final answer.

## Tools

| Tool | What it does |
|---|---|
| `calculator` | Does math |
| `get_current_datetime` | Gets today's date and time |
| `days_between_dates` | Counts the days between two dates |
| `list_documents` | Lists the files the agent can open |
| `read_document_text` | Reads a file's text (first 8,000 characters) |
| `summarize_document` | Gives a summary and key points |
| `extract_details` | Finds people, organizations, dates, amounts and action items |

## Project files

| File | Purpose |
|---|---|
| `app.py` | The web page (Streamlit) |
| `agent.py` | The agent loop |
| `tools.py` | Calculator and date tools |
| `document_tools.py` | Document tools |
| `doc_reader.py` | Reads text from PDF and TXT files |
| `intelligence.py` | Asks Gemini to analyze a document |
| `requirements.txt` | Python packages needed |
| `sample_docs/` | Files the agent is allowed to open |

## Setup (Windows)

You need [Python](https://www.python.org/downloads/) 3.10 or newer and a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

Open a terminal in the `task4` folder and run these one at a time.

**1. Create a virtual environment:**

```bash
python -m venv venv
```

**2. Turn it on:**

```bash
venv\Scripts\activate
```

**3. Install the packages:**

```bash
pip install -r requirements.txt
```

**4. Create a file named `.env`** in the `task4` folder:

```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

The `GEMINI_MODEL` line is optional.

> **Important:** never upload `.env` to GitHub. Add `.env` and `venv/` to your `.gitignore` file.

## Run the app

```bash
streamlit run app.py
```

The app opens in your browser, usually at `http://localhost:8501`.

To test the agent in the terminal instead:

```bash
python agent.py
```

## Example instructions

- `How many days are left from today until 2026-12-19, and how many hours is that?`
- `List the documents, then summarize sample.txt.`
- `Extract the important details from sample.txt and count how many dates it mentions.`
- `What is (250 + 150) / 4 ?`

## Safety

- The document tools only open files inside `sample_docs`.
- Each Gemini request times out after 60 seconds.
- Document text is sent to Google's Gemini API, so do not upload private or confidential files.

## Limitations

- Only PDF and TXT files are supported.
- Scanned (image-only) PDFs cannot be read.
- Long documents are cut off: 8,000 characters when reading, 30,000 when summarizing or extracting.
- Each request is independent. The agent does not remember earlier ones.
- AI answers can be wrong, so check important details.