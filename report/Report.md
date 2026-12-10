# Lab Assignment 1 — Phase I
# Film-Production Location and Permit Coordination Assistant

**Group 72 | Conversational AI | BITS Pilani WILP**

## Team

| Member | Registration number |
|---|---|
| Karthik S Kashyap | 2025AA05388 |
| Rahul L Shinde | 2025AB05058 |
| Viswanatha Reddy M | 2025AA05375 |
| Ashay Viju Gund | 2024AD05480 |

> Complete individual technical contributions, video timestamps, and repository evidence using the team's actual work. Do not infer or invent individual contributions.

## Abstract

This project implements a Streamlit conversational assistant for coordinating filming locations, permit status, location restrictions, date availability, and booking requests. It uses Python, SQLite, and a rule-based NLP pipeline comprising intent detection, entity extraction, and session-based conversation memory. Backend rules validate location existence, permit approval and validity, dates, booking conflicts, and explicit confirmation before chatbot booking creation. The location and permit records are synthetic demonstration data, not live municipal records.

## 1. Problem Definition and Objectives

Film production teams must identify suitable locations, understand restrictions, verify permit approval, and avoid conflicting reservations. The assistant centralizes these checks in a conversational interface.

Objectives:
1. Discover filming locations by city.
2. Retrieve permit status for one or more locations.
3. Return location-specific restrictions.
4. Check availability for a requested filming date.
5. Validate permit approval and availability before booking.
6. Require explicit confirmation before chatbot booking creation.
7. Retain relevant location context across follow-up questions.
8. Gracefully reject invalid locations, incomplete booking requests, and duplicate bookings.

**Target users:** Production coordinators and crew members.  
**Scope:** Synthetic sample data and local SQLite records. No live permit authority, calendar provider, external booking service, or notification service is integrated.

## 2. Conversational Use Cases

| Use case | Example input | Expected behaviour |
|---|---|---|
| Location discovery | `Show me locations in Bangalore` | Return matching location records and identifiers. |
| Permit status | `Which of these locations have approved permits?` | Reuse previously selected locations and retrieve permit statuses. |
| Restrictions | `What are the restrictions for these locations?` | Reuse prior location context and return each location's restrictions. |
| Availability | `Are these locations available on 25 January 2027?` | Check each selected location for the requested date. |
| Booking | `Book location L001 on 25 January 2027` | Check availability and permit validity, request confirmation, and create only after Yes. |

### Sample Bangalore locations returned in the demonstration

| Location ID | Location name | City | Type | Restriction |
|---|---|---|---|---|
| L001 | Palace Grounds | Bangalore | Outdoor | Noise restrictions after 10 PM |
| L003 | Riverside Park | Bangalore | Outdoor | Environmental clearance required |
| L005 | City Studio | Bangalore | Studio | Maximum 50 people |

The sample CSV contains five location records in total. The chatbot's Bangalore query returned the three records above. See `data/sample_locations.csv` for the complete sample dataset.

## 3. System Architecture and Data Flow

```text
+-----------------------+
| User / Production Team|
+-----------+-----------+
            |
            v
+-------------------------------+
| Streamlit UI (app.py)         |
| Dashboard, locations, permits,|
| availability, booking, history,|
| chatbot, testing               |
+---------------+---------------+
                |
                v
+-------------------------------+
| NLP / Dialogue (nlp_engine.py)|
| Intent detection, entity/date  |
| extraction, context resolution |
+---------------+---------------+
                |
                v
+-------------------------------+
| Conversation Memory           |
| (memory.py)                   |
| Selected locations, dialogue  |
| context, pending confirmation |
+---------------+---------------+
                |
                v
+-------------------------------+
| Backend Business Logic        |
| (backend.py)                  |
| Permit, restrictions,         |
| availability, booking rules   |
+---------------+---------------+
                |
                v
+-------------------------------+
| Data Access (database.py)     |
| SQLite: locations, permits,   |
| bookings                      |
+-------------------------------+
```

### Component responsibilities

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit interface, navigation, chatbot display, session state, and functional testing page. |
| `nlp_engine.py` | Rule-based intent recognition, entity extraction, date parsing, and dialogue processing. |
| `memory.py` | Maintains selected locations, conversation context, and pending booking state in the Streamlit session. |
| `backend.py` | Applies rules for restrictions, permit validity, availability, booking creation, and booking history. |
| `database.py` | Initializes SQLite tables and provides database access functions. |
| `data/sample_locations.csv` | Sample location data used to seed the demonstration database. |
| `tests/` | Automated unit tests; execute them in the final target environment before reporting their result. |

### Booking workflow

1. User submits a location and filming date.
2. NLP detects booking intent and extracts location/date.
3. Backend verifies the location exists.
4. Backend checks restrictions, permit approval/validity, and availability.
5. If valid, chatbot asks for confirmation.
6. Yes creates the booking; No cancels the pending request.
7. An existing booking for the same location/date is rejected.

## 4. Implementation and Technology Choices

| Area | Implementation |
|---|---|
| Language | Python |
| UI | Streamlit |
| Data processing | pandas |
| NLP/dialogue | Rule-based keyword intent recognition, entity/date extraction, and conversation context resolution |
| Business logic | Python backend functions |
| Persistence | SQLite |
| Sample data | CSV |
| Testing | Manual Streamlit scenarios and Python `unittest` |

### Functional modules

- **Home dashboard:** Summary counts for locations, permits, and bookings.
- **View Locations:** Displays location records.
- **Check Permits:** Retrieves permit status and validity.
- **Check Availability:** Checks a location for a selected date.
- **Create Booking:** Validates location, restrictions, permit, and availability before creating a booking.
- **Booking History:** Displays bookings with an optional location filter.
- **AI Chatbot:** Conversational location, permit, restriction, availability, and booking requests.
- **Testing & Administration:** Runs predefined functional checks and displays database summary information.

### NLP and conversation memory

The current chatbot uses a **rule-based NLP pipeline**, not a general-purpose LLM. It identifies configured intents and extracts entities such as location identifiers and dates. Conversation memory allows follow-up questions to refer to locations returned in earlier responses. Context is held in Streamlit session state and is not durable across separate browser sessions.

## 5. Testing Methodology and Observed Results

The following manual test results are based on the observed Streamlit interactions and screenshots shared during the test run. These manual tests are separate from automated unit tests.

| Test ID | Input / scenario | Expected behaviour | Observed result | Status |
|---|---|---|---|---|
| TC01 | `Show me locations in Bangalore` | Return matching locations. | Returned L001 Palace Grounds, L003 Riverside Park, L005 City Studio. | PASS |
| TC02 | `Which of these locations have approved permits?` | Reuse previous locations and check permits. | Three approved permit records returned. | PASS |
| TC03 | `What are the restrictions for these locations?` | Reuse context and return each restriction. | Restrictions for L001, L003, L005 returned. | PASS |
| TC04 | `Are these locations available on 25 January 2027?` | Check all remembered locations. | L001 already booked; L003 and L005 available. | PASS |
| TC05 | `Book location L001 on 25 January 2027`, then `Yes`. | Validate, ask confirmation, create after Yes. | Booking created; ID shown: `B8203BBAD`. | PASS |
| TC06 | Multi-turn location, permit, restrictions, availability dialogue. | Retain location context across follow-ups. | Reused L001, L003, L005 across questions. | PASS |
| TC07 | `Check permit status for location L999` | Gracefully reject unknown permit lookup. | `No matching permit records found.` | PASS |
| TC08 | `Is location L999 available on 25 January 2027?` | Gracefully reject unknown location. | `Location ID not found.` Success was false. | PASS |
| TC09 | `Book L001` | Ask for missing filming date; do not book. | Requested location and filming date and provided an example. | PASS |
| TC10 | `Book location L003 on 26 January 2027`, then `No`. | Cancel pending request. | `Booking request cancelled. No booking was created.` | PASS |
| TC11 | Repeat `Book location L001 on 25 January 2027`. | Reject duplicate booking. | `Location is already booked on this date.` Success was false. | PASS |

**Manual test summary: 11/11 scenarios passed** in the observed application run.

### Screenshot evidence register

The following screenshot slots are intentionally blank in the Word report. Insert the corresponding genuine screenshots after capturing or verifying them. Store image files under `evidence/screenshots/` and retain the filenames below.

| Evidence filename | Evidence shown |
|---|---|
| `TC01_Location_Discovery.png` | Bangalore location results |
| `TC02_Permit_Status_Context.png` | Permit status for previous locations |
| `TC03_Restrictions_Context.png` | Restrictions for previous locations |
| `TC04_Availability_Context.png` | Availability for remembered locations on 25 January 2027 |
| `TC05A_Booking_Confirmation_Request.png` | Booking validation and Yes/No prompt |
| `TC05B_Booking_Created.png` | Successful booking and booking ID |
| `TC06A_Memory_Location_and_Permit.png` | Location discovery and permit follow-up |
| `TC06B_Memory_Restrictions_and_Availability.png` | Restrictions and availability follow-ups |
| `TC07_Invalid_Location_Permit.png` | Invalid permit lookup for L999 |
| `TC08_Invalid_Location_Availability.png` | Invalid availability lookup for L999 |
| `TC09_Incomplete_Booking.png` | Missing-date clarification |
| `TC10_Booking_Cancellation.png` | No response and cancellation |
| `TC11_Duplicate_Booking.png` | Duplicate booking rejection |
| `TC12_Automated_Unit_Tests.png` | Terminal output from automated unit tests; pending until executed |

### Automated unit testing — pending verification

Run from the repository root in the target Linux environment:

```bash
python3 -m unittest discover -s tests -v
```

Record only the actual execution result:

- Environment/Python version: `[Complete after execution]`
- Tests executed: `[Actual count]`
- Result: `[PASS/FAIL based on terminal output]`
- Screenshot: `evidence/test_results/TC12_Automated_Unit_Tests.png`

**Do not mark automated tests as passed until the command succeeds in the target environment.**

## 6. Limitations and Known Constraints

1. NLP is rule-based, not a general-purpose LLM, and depends on configured keywords and extraction patterns.
2. Conversation context is stored in Streamlit session state and is not durable across separate browser sessions.
3. Location and permit records are synthetic demonstration data.
4. There is no connection to real municipal permit systems, external production calendars, or notification services.
5. Current testing covers selected functional and negative scenarios. Broader robustness, security, concurrency, and integration testing remains necessary.
6. This is a Phase I prototype, not a production-grade booking platform.

## 7. Reproduction Instructions

### 7.1 Project prerequisites

- Python 3.9 or newer, subject to target-environment compatibility.
- Packages listed in `requirements.txt`.
- Project source files and the `data/` and `tests/` directories.
- Internet access for the first-time dependency installation, unless the packages are already available in the environment.

### 7.2 Obtain the project

Clone the Group 72 repository and move into its root directory:

```bash
git clone https://github.com/rahullshinde/Group_72_Conversational_AI.git
cd Group_72_Conversational_AI
```

If the repository has already been downloaded, open a terminal in the extracted project root instead.

### 7.3 Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

If the environment uses a virtual environment, activate it before installing dependencies. On Linux, a typical setup is:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 7.4 Launch the Streamlit application locally

From the project root, run:

```bash
python3 -m streamlit run app.py
```

Streamlit normally prints a local URL such as `http://localhost:8501`. Open that address in the browser. In a hosted Linux lab such as Prayogshala, use the platform's **Open in browser / Preview / Port forwarding** facility for port `8501`, if provided. The exact control name depends on the lab environment.

### 7.5 Open the deployed Streamlit application

The deployed application URL must be inserted by the team after verifying that the public or course-accessible deployment is live:

**Streamlit application URL:** `[PASTE THE VERIFIED STREAMLIT APP URL HERE]`

1. Open the verified URL in a supported web browser.
2. Wait for the application to finish loading.
3. Confirm that the Film-Production Location Assistant home page appears.
4. Use the navigation panel to open **View Locations**, **Check Permits**, **Check Availability**, **Create Booking**, **Booking History**, **AI Chatbot**, and **Testing & Administration**.
5. If the app is unavailable, check the deployment status and logs, or launch it locally using Section 7.4.

> Do not submit the placeholder as the final link. Replace it with the actual deployed URL and test the link from a browser session that is not the deployment owner's session, where possible.

### 7.6 Feature walkthrough and screenshot evidence

Capture screenshots from the running Streamlit application. Each screenshot slot below is intentionally left blank in the Word report so the team can insert the actual screenshot. Use the same evidence filename in the repository.

#### Feature 1 — Home dashboard

**How to open:** Select **Home** from the left navigation panel.

**What it demonstrates:** The landing page, application identity, summary counts for locations, permits and bookings, and navigation to the other modules.

**Expected evidence:** The home page is visible and the summary cards/counts load without an application error.

**Screenshot filename:** `evidence/screenshots/FE01_Home_Dashboard.png`

**Screenshot to insert:**  
`[INSERT HOME DASHBOARD SCREENSHOT HERE]`

#### Feature 2 — View filming locations

**How to open:** Select **View Locations**.

**What it demonstrates:** The application displays the sample filming-location records, including location ID, name, city, type and restrictions.

**Example chatbot input:** `Show me locations in Bangalore`

**Observed conversational result:** The Bangalore query returned L001 Palace Grounds, L003 Riverside Park and L005 City Studio.

**Screenshot filename:** `evidence/screenshots/FE02_View_Locations.png`

**Screenshot to insert:**  
`[INSERT VIEW LOCATIONS SCREENSHOT HERE]`

#### Feature 3 — Check permit status

**How to open:** Select **Check Permits**, or use the AI Chatbot.

**Example chatbot input:** `Check permit status for location L001`

**What it demonstrates:** Permit status retrieval for a location. The multi-turn demonstration also asks which previously returned locations have approved permits.

**Observed conversational result:** The demonstrated Bangalore locations returned approved permit records.

**Screenshot filename:** `evidence/screenshots/FE03_Check_Permits.png`

**Screenshot to insert:**  
`[INSERT CHECK PERMITS SCREENSHOT HERE]`

#### Feature 4 — Check location restrictions

**How to open:** Use the AI Chatbot and ask for restrictions, or use the relevant location information in the application.

**Example chatbot input:** `What are the restrictions for these locations?`

**What it demonstrates:** Location-specific restrictions and reuse of previously selected locations in a follow-up question.

**Observed examples:** L001 has noise restrictions after 10 PM; L003 requires environmental clearance; L005 has a maximum capacity of 50 people.

**Screenshot filename:** `evidence/screenshots/FE04_Location_Restrictions.png`

**Screenshot to insert:**  
`[INSERT LOCATION RESTRICTIONS SCREENSHOT HERE]`

#### Feature 5 — Check availability

**How to open:** Select **Check Availability**, or use the AI Chatbot.

**Example chatbot input:** `Are these locations available on 25 January 2027?`

**What it demonstrates:** Availability checks against the application's local booking records for a specified date and one or more locations.

**Observed result in the recorded run:** L001 was already booked on that date; L003 and L005 were available.

**Screenshot filename:** `evidence/screenshots/FE05_Check_Availability.png`

**Screenshot to insert:**  
`[INSERT CHECK AVAILABILITY SCREENSHOT HERE]`

#### Feature 6 — Create a booking with explicit confirmation

**How to open:** Select **Create Booking**, or use the AI Chatbot.

**Example chatbot input:** `Book location L001 on 25 January 2027`

**What it demonstrates:** The system checks location availability and permit validity, then asks the user to confirm. The chatbot creates the booking only after an affirmative response.

**Observed result in the recorded run:** The user replied `Yes` and the application displayed a successful booking confirmation and booking ID.

**Screenshot filenames:**  
- `evidence/screenshots/FE06A_Booking_Confirmation_Request.png`
- `evidence/screenshots/FE06B_Booking_Created.png`

**Screenshot to insert — confirmation request:**  
`[INSERT BOOKING CONFIRMATION PROMPT SCREENSHOT HERE]`

**Screenshot to insert — successful booking:**  
`[INSERT SUCCESSFUL BOOKING SCREENSHOT HERE]`

#### Feature 7 — Booking history

**How to open:** Select **Booking History** from the navigation panel.

**What it demonstrates:** Displays booking records saved in the local SQLite database, allowing the user to review existing demonstration bookings.

**Screenshot filename:** `evidence/screenshots/FE07_Booking_History.png`

**Screenshot to insert:**  
`[INSERT BOOKING HISTORY SCREENSHOT HERE]`

#### Feature 8 — AI Chatbot and multi-turn conversation memory

**How to open:** Select **AI Chatbot**.

**Suggested conversation:**
1. `Show me locations in Bangalore`
2. `Which of these locations have approved permits?`
3. `What are the restrictions for these locations?`
4. `Are these locations available on 25 January 2027?`

**What it demonstrates:** The chatbot carries selected-location context into follow-up questions in the same Streamlit session. The conversation memory panel can be opened to inspect the session context, if displayed in the current UI.

**Screenshot filename:** `evidence/screenshots/FE08_Chatbot_Multi_Turn_Memory.png`

**Screenshot to insert:**  
`[INSERT CHATBOT MULTI-TURN SCREENSHOT HERE]`

#### Feature 9 — Testing and administration

**How to open:** Select **Testing & Administration**.

**What it demonstrates:** The application's built-in functional testing and database summary/administration view, according to the controls available in the submitted version.

**Screenshot filename:** `evidence/screenshots/FE09_Testing_Administration.png`

**Screenshot to insert:**  
`[INSERT TESTING AND ADMINISTRATION SCREENSHOT HERE]`

#### Feature 10 — Negative and edge-case handling

**How to open:** Select **AI Chatbot** and submit the following inputs.

| Scenario | Example input | Expected/observed behaviour |
|---|---|---|
| Invalid permit location | `Check permit status for location L999` | No matching permit records found. |
| Invalid availability location | `Is location L999 available on 25 January 2027?` | Location ID not found. |
| Incomplete booking | `Book L001` | Requests the missing filming date. |
| Booking cancellation | Start a valid booking and reply `No` | Cancels the pending request; no booking is created. |
| Duplicate booking | Attempt to book an already-booked location/date | Rejects the duplicate booking. |

**Screenshot filename:** `evidence/screenshots/FE10_Negative_Test_Cases.png`

**Screenshot to insert:**  
`[INSERT NEGATIVE AND EDGE-CASE SCREENSHOT HERE]`

#### Feature 11 — Automated unit-test execution

**How to run:** Open a terminal in the repository root and execute:

```bash
python3 -m unittest discover -s tests -v
```

**What it demonstrates:** The output of the Python automated unit-test suite. Capture the terminal only after executing the command in the target environment.

**Screenshot filename:** `evidence/test_results/TC12_Automated_Unit_Tests.png`

**Screenshot to insert:**  
`[INSERT ACTUAL AUTOMATED TEST TERMINAL OUTPUT HERE — AFTER EXECUTION]`

### 7.7 Evidence handling

- Save genuine screenshots under `evidence/screenshots/` and automated test output under `evidence/test_results/`.
- Use the filenames listed in this report so that the report and repository evidence remain consistent.
- Do not create illustrative screenshots or mark a feature as verified without running it.
- Ensure screenshots do not expose passwords, access tokens, private account information, or unrelated personal data.
- If the deployed app URL changes, update this report and `STREAM_LINK.txt`/README wherever applicable.

### 7.8 Run automated tests

From the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The app initializes its local SQLite database through its startup path. Follow any additional environment-specific instructions in the repository README.

## 8. Conclusion

The prototype demonstrates the five principal workflows: location discovery, permit checking, restrictions lookup, availability checking, and booking. Manual demonstrations show context reuse across permit, restriction, and availability follow-ups. They also demonstrate explicit booking confirmation, cancellation, duplicate-booking prevention, clarification for incomplete booking requests, and graceful handling of invalid location identifiers.

Remaining work includes executing and capturing automated unit-test results in the target environment, verifying evidence files and the deployed repository, completing individual contribution records, and preparing the group demonstration. Future improvements may include broader automated integration tests, stronger input validation, durable memory, and integration with authoritative permit and calendar services.

## 9. Submission Completion Checklist

- [ ] Confirm final GitHub repository matches the demonstrated application.
- [ ] Replace the Streamlit URL placeholder with the verified deployed application URL.
- [ ] Verify all evidence screenshots are saved in `evidence/`.
- [ ] Execute automated unit tests and record actual output.
- [ ] Verify README setup instructions in a clean environment.
- [ ] Complete each member's actual technical contribution and repository evidence.
- [ ] Add individual demonstration timestamps and demonstrated components after recording.
- [ ] Ensure report, repository, screenshots, and video describe the same version.
- [ ] Check assignment instructions for required naming and submission procedure.

## Appendix A — Key Demonstrated Outcomes

- Bangalore location search returned three matching sample locations.
- Permit and restrictions follow-ups reused prior location context.
- Availability was checked individually for all remembered locations.
- A valid booking was created only after explicit confirmation.
- A booking request was cancelled when the user replied No.
- An incomplete booking request triggered a request for the missing date.
- An invalid location ID was rejected in permit and availability checks.
- A duplicate booking attempt was rejected.

## Appendix B — Team Contribution Record

Complete from actual implementation ownership, repository history, and the group demonstration. Do not infer or invent contributions.

| Member | Registration number | Actual contribution/module | Video timestamp | Demonstrated component | Repository commit/file evidence |
|---|---|---|---|---|---|
| Karthik S Kashyap | 2025AA05388 | `[To be completed]` | `[mm:ss–mm:ss]` | `[To be completed]` | `[Commit/file]` |
| Rahul L Shinde | 2025AB05058 | `[To be completed]` | `[mm:ss–mm:ss]` | `[To be completed]` | `[Commit/file]` |
| Viswanatha Reddy M | 2025AA05375 | `[To be completed]` | `[mm:ss–mm:ss]` | `[To be completed]` | `[Commit/file]` |
| Ashay Viju Gund | 2024AD05480 | `[To be completed]` | `[mm:ss–mm:ss]` | `[To be completed]` | `[Commit/file]` |

---

**Document status:** Consolidated report draft. Manual test outcomes reflect screenshots shared during the test run. Automated test execution, screenshot-file verification, deployed URL confirmation, and individual contribution declarations remain pending.
