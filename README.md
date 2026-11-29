# AI Intern Take-Home Assignment

Python scripts for cleaning and analysing helpdesk tickets (basic NLP), fetching data from
a public API with error handling, plus written answers on prompts, RAG and AI safety.

## Project layout

```
ai-intern-assignment/
├── data/
│   ├── support_tickets.json     # input: raw noisy tickets
│   └── cleaned_tickets.json     # output of task 1 (generated)
├── task1_nlp_cleaner.py         # Part 1: cleaning, preprocessing, statistics
├── task2_api_client.py          # Part 2: API client with logging and fallback
├── ANSWERS.md                   # Part 3: written answers (Scenarios A, B, C)
├── requirements.txt             # dependencies
└── README.md
```

## Setup

Requires Python 3.9+ (developed on Python 3.13, Windows 11).

```powershell
git clone https://github.com/Rishav148-sys/ai-intern-assignment.git
cd ai-intern-assignment

python -m venv venv
venv\Scripts\Activate.ps1        # Windows PowerShell
# source venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
```

If PowerShell blocks the activation script, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

## How to run

**Task 1: ticket cleaning and analysis**

powershell
python task1_nlp_cleaner.py


Prints the number of valid tickets per category and the top 5 keywords, and saves the
cleaned, tokenized records to `data/cleaned_tickets.json`.

Expected output:


Tickets per category: {'IT': 3, 'HR': 2, 'Finance': 1}
Top 5 keywords: [('vpn', 2), ('days', 2), ('reset', 1), ('password', 1), ('urgent', 1)]


**Task 2: API client**

powershell
python task2_api_client.py                                   # normal run
python task2_api_client.py http://localhost:1/x              # connection error -> fallback
python task2_api_client.py https://jsonplaceholder.typicode.com/postss   # 404 -> fallback


A successful run logs the request and prints 5 cleaned documents. Any failure logs a
warning and returns 2 mock documents instead of crashing.

## Design notes

**Task 1**
- `clean_tickets` removes duplicate `ticket_id`s (first occurrence kept), drops tickets
  whose query is `None`, empty or whitespace-only, strips HTML tags and collapses spaces.
  HTML is removed before the emptiness check, so a query that is only a tag is also dropped.
- `preprocess_text` lowercases, keeps only alphanumeric tokens (`re.findall`), removes stop
  words, then applies a simple suffix-rule stemmer (bonus).
- `analyze_tickets` uses `collections.Counter` for category counts and the top 5 keywords.

**Task 2**
- `requests.get` uses a 10-second timeout, and `raise_for_status()` turns 4xx/5xx
  responses into exceptions.
- `Timeout`, `ConnectionError`, `HTTPError`, and malformed responses (`ValueError`,
  `KeyError`) are caught and logged with the `logging` module.
- On any failure the function logs a warning and returns two mock documents, so
  downstream code always receives a list.

## Assumptions

- Duplicates are detected by `ticket_id` only, and the first occurrence is kept.
- The stop-word list is the one suggested in the brief plus a few extras
  (`a, in, of, for, are, with, many, get`).
- The stemmer is a crude suffix-rule version (`ing`, `ed`, `s`, words longer than 4
  characters only), so short words like "days" are not stemmed and some results are not
  real words. A library such as nltk or spaCy would be more accurate.
- Hyphenated words such as "Wi-Fi" and "full-time" are split into two tokens because
  punctuation is treated as a separator.
- Keyword ties are broken by first appearance, so the last places in the top 5 are
  arbitrary when many words appear only once.

## Challenges encountered

- Creating the virtual environment takes a minute on my machine, and interrupting it with
  Ctrl+C leaves a broken `venv`; I deleted and recreated it.
- On Windows the venv is activated with `venv\Scripts\Activate.ps1` (the `source` command
  is for macOS/Linux), and it needs to be run from inside the project folder.
- A stale `.git/index.lock` file blocked `git add`; I confirmed no Git process was
  running and deleted the lock file.

## Notes

- `venv/` is excluded from Git via `.gitignore`.
- No API keys or secrets are used or committed.