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

Save the actual screenshots in `evidence/` with these names:

| Evidence filename | Evidence shown |
|---|---|
| `TC01_Location_Discovery.png` | Bangalore location results |
| `TC02_Permit_Status_Context.png` | Permit status for previous locations |
| `TC03_Restrictions_Context.png` | Restrictions for previous locations |
| `TC04_Availability_Context.png` | Availability for remembered locations on 25 January 2027 |
| `TC05A_Booking_Confirmation_Request.png` | Booking validation and Yes/No prompt |
| `TC05B_Booking_Created.png` | Successful booking and ID `B8203BBAD` |
| `TC06A_Memory_Location_and_Permit.png` | Location discovery and permit follow-up |
| `TC06B_Memory_Restrictions_and_Availability.png` | Restrictions and availability follow-ups |
| `TC07_Invalid_Location_Permit.png` | Invalid permit lookup for L999 |
| `TC08_Invalid_Location_Availability.png` | Invalid availability lookup for L999 |
| `TC09_Incomplete_Booking.png` | Missing-date clarification |
| `TC10_Booking_Cancellation.png` | No response and cancellation |
| `TC11_Duplicate_Booking.png` | Duplicate booking rejection |
| `TC12_Automated_Unit_Tests.png` | Pending: terminal output from automated unit tests |

This is an evidence checklist, not proof that each file has been saved. Verify all image files before submission.

### Automated unit testing — pending verification

Run from the repository root in the target Linux environment:

```bash
python3 -m unittest discover -s tests -v
```

Record only the actual execution result:

- Environment/Python version: `[Complete after execution]`
- Tests executed: `[Actual count]`
- Result: `[PASS/FAIL based on terminal output]`
- Screenshot: `evidence/TC12_Automated_Unit_Tests.png`

**Do not mark automated tests as passed until the command succeeds in the target environment.**

## 6. Limitations and Known Constraints

1. NLP is rule-based, not a general-purpose LLM, and depends on configured keywords and extraction patterns.
2. Conversation context is stored in Streamlit session state and is not durable across separate browser sessions.
3. Location and permit records are synthetic demonstration data.
4. There is no connection to real municipal permit systems, external production calendars, or notification services.
5. Current testing covers selected functional and negative scenarios. Broader robustness, security, concurrency, and integration testing remains necessary.
6. This is a Phase I prototype, not a production-grade booking platform.

## 7. Reproduction Instructions

### Requirements

- Python 3.9 or newer, subject to target-environment compatibility.
- Packages listed in `requirements.txt`.
- Project source files and `data/`, `tests/` directories.

### Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### Start the application

```bash
python3 -m streamlit run app.py
```

For hosted Linux environments, use the platform's supported preview or port-forwarding configuration if required.

### Run automated tests

```bash
python3 -m unittest discover -s tests -v
```

The app initializes its local SQLite database through its startup path. Follow any additional environment-specific instructions in the repository README.

## 8. Conclusion

The prototype demonstrates the five principal workflows: location discovery, permit checking, restrictions lookup, availability checking, and booking. Manual demonstrations show context reuse across permit, restriction, and availability follow-ups. They also demonstrate explicit booking confirmation, cancellation, duplicate-booking prevention, clarification for incomplete booking requests, and graceful handling of invalid location identifiers.

Remaining work includes executing and capturing automated unit-test results in the target environment, verifying evidence files and the deployed repository, completing individual contribution records, and preparing the group demonstration. Future improvements may include broader automated integration tests, stronger input validation, durable memory, and integration with authoritative permit and calendar services.

## 9. Submission Completion Checklist

- [ ] Confirm final GitHub repository matches the demonstrated application.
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

**Document status:** Consolidated Markdown report draft. Manual test outcomes reflect screenshots shared during the test run. Automated test execution, screenshot-file verification, and individual contribution declarations remain pending.
