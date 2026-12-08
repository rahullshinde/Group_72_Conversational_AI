# Group 72 — Film-Production Location and Permit Coordination Assistant

A Streamlit conversational assistant for coordinating filming locations, permit status, location restrictions, date availability and booking requests. The current implementation uses Python, Streamlit, SQLite and a rule-based NLP pipeline (intent detection, entity extraction and conversation memory).

## Current capabilities

- Browse and filter sample filming locations.
- Check permit status and permit validity dates.
- Review location restrictions.
- Check availability for a location and filming date.
- Create a booking through the chatbot confirmation flow.
- View booking history.
- Retain selected context across conversational turns.

> The chatbot currently uses rule-based NLP. It should not be described as an LLM-powered system unless an LLM integration is added and tested separately.

## Project structure

```text
app.py                 Streamlit user interface
backend.py             Booking, permit, availability and restriction logic
database.py             SQLite schema, seed data and database access
nlp_engine.py          Intent detection, entity extraction and dialogue routing
memory.py              Conversation context and follow-up reference handling
data/sample_locations.csv  Synthetic sample location data
tests/                 Automated tests
evidence/              Actual test transcripts and screenshots
requirements.txt       Python dependencies
CONTRIBUTIONS.md       Four-member contribution record
```

## Prerequisites

- Python 3.9 or newer
- pip

## Run locally (Windows PowerShell)

```powershell
cd path\to\Group_72_Conversational_AI
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks environment activation, run the app using `.venv\Scripts\python.exe -m streamlit run app.py` after installing dependencies into that environment.

The application initializes its SQLite database through the project's database initialization code. The database file is created locally; use synthetic/sample records for demonstrations.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

Record the actual test output and date in the report. Do not report a test as passed until it has been executed in the target environment.

## Main conversational examples

Use the location IDs and dates present in the current sample database.

- `Show all filming locations`
- `Check permit for L001`
- `What are the restrictions for L001?`
- `Is L001 available on 20 January 2027?`
- `Book L001 on 20 January 2027` (the chatbot should ask for confirmation before creating the booking)
- Reply `Yes` to confirm or `No` to cancel a pending chatbot booking.
- `Show booking history`

Actual responses depend on current database records and permit validity dates.

## Architecture summary

User message → Streamlit interface → NLP intent/entity extraction → conversation memory/context resolution → backend business rules → SQLite database → response rendered in Streamlit.

The backend enforces date format, location existence, booking conflicts and permit approval/validity before creating a booking. The chatbot confirmation step is a dialogue-level approval gate; the direct booking form in the UI is a separate explicit user action.

## Limitations to disclose

- NLP is rule-based and depends on configured keywords and extraction patterns; it is not a general-purpose language model.
- The sample dataset is synthetic/demo data and does not represent live municipal permit systems.
- No external permit authority or production calendar is connected.
- Multi-turn context is held in Streamlit session memory and is not a durable cross-session user profile.
- The app should be tested with valid, invalid, incomplete and conflicting requests before submission.

## Team and academic integrity

See `CONTRIBUTIONS.md`. Each member must verify and document their actual code ownership, commits, technical challenge and demonstration segment. Disclose AI assistance in the report according to course rules. Do not fabricate test results, commits, individual contributions or demonstration evidence.


## Phase I evidence and report

- `Group_72_A1_PhaseI_Report_DRAFT.pdf` — draft technical report; review and complete identity/contribution fields before submission.
- `docs/ARCHITECTURE.md` and `docs/architecture.png` — architecture explanation and diagram.
- `docs/TEST_MATRIX.md` — observed manual test matrix.
- `evidence/conversation_transcripts.txt` — observed conversation summaries.
- `evidence/*.png` — screenshots from the Streamlit demonstrations.

The report is a draft. The four-member contribution matrix, actual repository commit/tag, Microsoft Stream recording URL and any required institutional identifiers must be completed by the team. Confirm all facts, rerun automated tests on the final commit, and follow the assignment portal's current submission instructions.
