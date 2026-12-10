# Group 72 — Film-Production Location and Permit Coordination Assistant

A conversational application for exploring filming locations, checking permit information and location restrictions, checking date availability, and managing filming bookings.

The project is developed by **Group 72** for the BITS Pilani Work Integrated Learning Programme (WILP). It is implemented in Python with a Streamlit interface, a rule-based natural-language processing (NLP) module, SQLite persistence, and session-based conversation memory.

> **Implementation note:** The current chatbot uses rule-based intent detection and entity extraction. It is not connected to a large language model (LLM), an external AI API, a government permit portal, or a live production scheduling system. The location and permit records are demonstration data.

---

## 1. Project purpose

Film production planning involves coordinating locations, checking whether filming is permitted, understanding location-specific restrictions, confirming date availability, and recording bookings. This project demonstrates how a conversational interface can bring these tasks together in one application.

The assistant is designed to help a user:

1. Discover sample filming locations by city.
2. Check the permit status associated with a location.
3. Review restrictions associated with a location.
4. Check whether a location is already booked for a requested date.
5. Request a booking after availability and permit validation.
6. Confirm or cancel a pending booking through a conversational Yes/No response.
7. Review existing booking records.
8. Continue a conversation using context retained during the current Streamlit session.

### Intended users

The prototype is intended for demonstration and academic evaluation. It illustrates a possible workflow for production coordinators and users who need to check location information and initiate filming bookings.

---

## 2. Main features

| Feature | Description |
|---|---|
| Location discovery | Displays sample locations and their city, type, and restrictions. |
| Permit checking | Retrieves permit status for one or more locations. |
| Restriction lookup | Displays the restrictions recorded for a location. |
| Availability checking | Checks whether a location has an existing booking for the requested date. |
| Booking validation | Checks location existence, date validity, availability, and permit approval/validity before creating a booking. |
| Booking confirmation | The chatbot asks the user to reply `Yes` or `No` before completing a pending conversational booking. |
| Booking history | Displays booking records stored in SQLite. |
| Conversation memory | Retains relevant context, such as selected locations and dates, during the active Streamlit session. |
| Testing and administration | Provides application-level testing/administration functions available in the user interface. |

---

## 3. System architecture

The application follows a layered architecture. Each module has a separate responsibility so that the user interface, language handling, business rules, conversation context, and data storage are not all implemented in one file.

### 3.1 Request and response flow

```text
+-----------------------------+
|            User             |
|  Chat message / UI input    |
+--------------+--------------+
               |
               v
+-----------------------------+
|       Streamlit UI          |
|          src/app.py         |
| Navigation, forms, chat     |
+--------------+--------------+
               |
               v
+-----------------------------+
|    NLP and Dialogue Logic   |
|      src/nlp_engine.py      |
| Intent and entity extraction|
| Request routing             |
+--------------+--------------+
               |
               v
+-----------------------------+
|     Conversation Memory     |
|        src/memory.py        |
| Session context and follow- |
| up reference resolution     |
+--------------+--------------+
               |
               v
+-----------------------------+
|      Business Logic         |
|       src/backend.py        |
| Permit/date/availability    |
| validation and bookings     |
+--------------+--------------+
               |
               v
+-----------------------------+
|       Data Access           |
|      src/database.py        |
| SQLite operations and       |
| sample data initialization  |
+--------------+--------------+
               |
               v
+-----------------------------+
|        SQLite DB            |
| locations / permits /       |
| bookings                    |
+-----------------------------+
               |
               v
+-----------------------------+
| Response rendered in        |
| the Streamlit interface     |
+-----------------------------+
```

The diagram is a logical view of the request flow. Conversation memory is used by the dialogue layer to resolve follow-up messages; business logic accesses the database through the database module.

### 3.2 Component responsibilities

| Component | File | Responsibility |
|---|---|---|
| User interface | `src/app.py` | Streamlit pages, navigation, chatbot interface, forms, tables, and display of results. |
| NLP and dialogue manager | `src/nlp_engine.py` | Rule-based intent detection, location/date extraction, and conversational request handling. |
| Conversation memory | `src/memory.py` | Maintains context such as selected locations, city, date, and pending booking during the current session. |
| Business logic | `src/backend.py` | Validates dates, locations, permit status and validity, availability, restrictions, and booking operations. |
| Database access | `src/database.py` | Creates SQLite tables, initializes sample records, and provides database operations. |
| Sample data | `src/data/sample_locations.csv` | Supplies the demonstration filming-location records. |

### 3.3 Data model

The SQLite database contains three main tables:

| Table | Purpose | Important information |
|---|---|---|
| `locations` | Stores filming-location information. | Location ID, name, city, type, restrictions. |
| `permits` | Stores permit information associated with locations. | Permit ID, location ID, status, validity start and end dates. |
| `bookings` | Stores filming booking records. | Booking ID, location ID, shoot date, booking status. |

The booking table enforces uniqueness for the combination of location and shoot date, helping prevent duplicate bookings for the same location/date.

---

## 4. Technology stack

| Technology | Usage |
|---|---|
| Python | Application and business-logic implementation. |
| Streamlit | Web-based user interface and conversational interaction. |
| SQLite | Local relational database. |
| Pandas | Tabular data handling and display in the application. |
| Python standard library | CSV handling, date validation, regular expressions, UUID generation, and database connectivity. |
| `unittest` | Automated unit-test framework. |

The application does not require a separately installed database server. SQLite is included with standard Python distributions.

---

## 5. Repository structure

```text
Group_72_Conversational_AI/
│
├── report/
│   ├── Group_72_A1_PhaseI_Complete_Report.md
│   └── Group_72_A1_PhaseI_Report_DRAFT.pdf
│
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── backend.py
│   ├── database.py
│   ├── nlp_engine.py
│   ├── memory.py
│   └── data/
│       └── sample_locations.csv
│
├── tests/
│   ├── test_core.py
│   ├── test_backend.py
│   ├── test_chatbot.py
│   └── test_database.py
│
├── evidence/
│   ├── screenshots/
│   └── conversation_transcripts.txt
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── architecture.png
│   └── TEST_MATRIX.md
│
├── README.md
├── requirements.txt
├── .env.example
├── CONTRIBUTIONS.md
├── STREAM_LINK.txt
└── .gitignore
```

The structure above describes the intended final repository layout. If `src/__init__.py`, `evidence/screenshots/`, or `STREAM_LINK.txt` has not yet been added to the repository, create it as part of the final project organization. The current evidence screenshots may be stored directly in `evidence/` until they are moved into `evidence/screenshots/`.

---

## 6. Prerequisites

The following software is required:

- **Python 3.9 or newer**. Python 3.11 or 3.12 is recommended.
- **pip**, the Python package installer.
- A terminal:
  - Windows: PowerShell or Command Prompt.
  - Linux: Terminal.
- Git, if cloning the repository from GitHub.

Check the installed Python version:

```bash
python3 --version
```

On Windows, use:

```powershell
python --version
```

The project uses SQLite through Python's standard library. A separate SQLite server installation is not required.

---

## 7. Setup and installation

### 7.1 Obtain the project

Clone the repository:

```bash
git clone https://github.com/rahullshinde/Group_72_Conversational_AI.git
cd Group_72_Conversational_AI
```

Alternatively, download the repository ZIP from GitHub and extract it. Open a terminal in the extracted project root (the directory containing `requirements.txt`).

### 7.2 Create a virtual environment

**Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation for the current terminal session, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

A virtual environment keeps this project's Python packages separate from other applications on the machine.

### 7.3 Install dependencies

With the virtual environment activated, run:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The repository's `requirements.txt` lists:

- `streamlit`
- `pandas`

No API key or external service credential is required by the current implementation.

### 7.4 Environment configuration

The current application does not require environment variables or external API credentials. `.env.example` is retained as a configuration template for possible future extensions.

Do not place passwords, API keys, or other secrets in the repository. If environment variables are introduced in a future version, document their names and purpose in `.env.example` and keep the actual `.env` file out of Git.

---

## 8. Run the application

Run the following command from the **project root**, where the `src/` directory is located:

```bash
python -m streamlit run src/app.py
```

Streamlit starts a local web server and prints a local URL in the terminal, normally:

```text
http://localhost:8501
```

Open the displayed URL in a browser.

On a Linux lab machine or remote environment, use the URL or preview mechanism provided by that environment. If the environment requires a specific port or host binding, follow its instructions.

### Database initialization

The application initializes the SQLite database when the Streamlit application starts. The database module creates the required tables and loads the demonstration records from:

```text
src/data/sample_locations.csv
```

The database is local to the project environment. It is not a shared production database.

---

## 9. Expected inputs and outputs

The chatbot accepts natural-language requests that match the intents and extraction patterns implemented in the rule-based NLP module. Use the sample location IDs and dates in the current database.

### 9.1 Sample location data

The supplied CSV currently contains five demonstration locations:

| Location ID | Location name | City | Type | Restriction |
|---|---|---|---|---|
| L001 | Palace Grounds | Bangalore | Outdoor | Noise restrictions after 10 PM |
| L002 | Heritage Villa | Mysore | Indoor | No structural modifications |
| L003 | Riverside Park | Bangalore | Outdoor | Environmental clearance required |
| L004 | Old Fort | Mysore | Historical | No heavy equipment |
| L005 | City Studio | Bangalore | Studio | Maximum 50 people |

These are synthetic demonstration records, not verified real-world filming venues.

### 9.2 Example chatbot requests

| User input | Expected application behaviour |
|---|---|
| `Show me locations in Bangalore` | Displays matching Bangalore locations, such as L001, L003, and L005. |
| `Check permit status for location L001` | Displays the permit record/status for L001. |
| `What are the restrictions for location L001?` | Displays the restriction recorded for Palace Grounds. |
| `Is location L001 available on 25 January 2027?` | Checks the booking table for L001 on the requested date and reports availability or an existing booking. |
| `Book location L003 on 26 January 2027` | Validates the date, location, availability and permit; if valid, asks the user to confirm. |
| `Yes` | Confirms a pending conversational booking if the previous assistant response requested confirmation. |
| `No` | Cancels the pending conversational booking; no booking is created. |
| `Show booking history` | Displays booking records stored in the database. |

Actual outputs depend on the database contents at the time of execution. A location that was previously booked may no longer be available for the same date.

### 9.3 Booking validation behaviour

Before a booking is created, the backend checks:

1. Whether the supplied date can be parsed in the expected `YYYY-MM-DD` format.
2. Whether the location ID exists.
3. Whether the location is already booked for that date.
4. Whether a permit record exists.
5. Whether the permit status is `Approved`.
6. Whether the requested filming date falls within the permit validity period.

If validation succeeds, the chatbot requests confirmation. A `Yes` response completes the pending conversational booking; a `No` response cancels it.

The application also provides a direct booking interface. The conversational confirmation step applies to the chatbot booking flow.

---

## 10. Testing

The project includes manual test evidence and a Python `unittest` test suite.

### 10.1 Run automated tests

From the project root, run:

```bash
python -m unittest discover -s tests -v
```

To check Python syntax before running the tests:

```bash
python -m compileall -q src tests
```

A successful syntax check produces no error output. The unit-test command prints the individual test names and a final summary.

**Important:** Run these commands against the final version of the repository and record the actual output. Do not describe automated tests as passed until they have been executed successfully in the target environment. Some test files may be placeholders until test cases are implemented, and imports must match the final `src` package structure.

### 10.2 Manual test scenarios

The manual test matrix is maintained in `docs/TEST_MATRIX.md`. The evidence directory contains screenshots and conversation transcripts for scenarios including:

- Location discovery.
- Permit status checking.
- Location restriction lookup.
- Availability checking.
- Booking confirmation and successful creation.
- Multi-turn context and follow-up questions.
- Invalid location handling.
- Incomplete booking requests.
- Booking cancellation.
- Duplicate booking prevention.

Manual UI evidence and automated unit-test results are different forms of verification. Report them separately.

---

## 11. Limitations and assumptions

The following limitations apply to the current prototype:

1. **Rule-based NLP:** Intent detection and entity extraction rely on configured rules, keywords and patterns. Requests phrased in unexpected ways may not be interpreted correctly.
2. **No LLM integration:** The application does not currently call a large language model or external generative-AI service.
3. **Demonstration data:** The five sample locations and associated permit records are synthetic data for testing and demonstration.
4. **No authority integration:** The application is not connected to municipal, government, property-owner, or film-permit authority systems.
5. **No live production calendar:** Availability is determined from the application's local booking database, not from an external venue calendar.
6. **Session-based memory:** Conversation context is maintained within the active Streamlit session. It is not a persistent user profile and should not be assumed to survive a new session.
7. **Local SQLite storage:** The database is suitable for a small prototype and demonstration. It is not configured as a multi-user production database.
8. **Limited language coverage:** The chatbot is designed around the intents and input patterns implemented for this project; it is not a general-purpose conversational assistant.
9. **No real booking authority:** A successful booking records a demonstration booking in the local database. It does not constitute a real-world venue reservation or permit approval.

---

## 12. Team ownership and contributions

This project is developed by **Group 72**.

| Team member | Registration number |
|---|---|
| Karthik S Kashyap | 2025AA05388 |
| Rahul L Shinde | 2025AB05058 |
| Viswanatha Reddy M | 2025AA05375 |
| Ashay Viju Gund | 2024AD05480 |

The detailed ownership of modules, individual contributions, commit references, technical challenges, and demonstration responsibilities must be maintained in [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md).

Each team member should verify that the contribution information reflects work they actually performed and can explain during the demonstration. Do not infer or fabricate individual ownership.

---

## 13. Project documentation and evidence

| Resource | Description |
|---|---|
| `report/Group_72_A1_PhaseI_Complete_Report.md` | Detailed Phase I report in Markdown format. |
| `report/Group_72_A1_PhaseI_Report_DRAFT.pdf` | PDF report draft; review and complete before final submission. |
| `docs/ARCHITECTURE.md` | Architecture description. |
| `docs/architecture.png` | Architecture diagram. |
| `docs/TEST_MATRIX.md` | Manual test cases and observed results. |
| `evidence/` | Screenshots and conversation transcript evidence. |
| `CONTRIBUTIONS.md` | Team ownership and contribution record. |
| `STREAM_LINK.txt` | Location for the final demonstration video link, once available. |

---

## 14. Future enhancements

Possible extensions beyond the current prototype include:

- Integrating a language model for more flexible natural-language understanding.
- Connecting to verified permit-authority data sources, where access is available.
- Integrating real venue calendars and booking services.
- Adding user authentication and role-based access.
- Moving from local SQLite storage to a managed database for multi-user deployment.
- Adding persistent conversation history and audit logs.
- Expanding automated test coverage for database operations, backend validation, and end-to-end chatbot workflows.

These are proposed enhancements and are not claims about functionality currently implemented.

---

## 15. Academic and implementation note

This repository documents an academic prototype. Demonstration records, screenshots, and test results should correspond to the version of the application submitted by the team.

Before submission:

- Run the application from a clean environment using the instructions above.
- Run the automated test suite and retain the actual output.
- Verify the manual test matrix against the latest screenshots.
- Complete the team contribution record.
- Add the final demonstration video URL to `STREAM_LINK.txt`.
- Review the report and ensure that all statements match the submitted code.
- Disclose external or AI-assisted work in accordance with the applicable course requirements.

**Project:** Film-Production Location and Permit Coordination Assistant  
**Group:** 72  
**Programme:** BITS Pilani WILP
