# Group 72 — Manual Test Matrix

| ID | Requirement | Input / sequence | Actual observed result | Evidence |
|---|---|---|---|---|
| T1 | Location discovery | Show locations in Bangalore | L001, L003, L005 displayed | 04_multiturn_permit_memory.png |
| T2 | Permit status + context | Which of these locations have approved permits? | All three returned Approved | 04_multiturn_permit_memory.png |
| T3 | Restrictions + context | What are the restrictions for these locations? | Restrictions returned for all three | 05_multiturn_restrictions_memory.png |
| T4 | Multi-location availability | Are these locations available on 25 January 2027? | L001, L003, L005 reported available | 06_multilocation_availability.png |
| T5 | Booking confirmation | Book L001 on 20 January 2027; Yes | Booking created, ID B1D90AC39 | 01_booking_confirmed.png |
| T6 | Incomplete input | Book L001 | Asked for a filming date | Screenshot previously shared; capture/store in evidence if available |
| T7 | Duplicate prevention | Repeat L001 booking on 20 January 2027 | Rejected as already booked | 02_duplicate_booking_rejected.png |
| T8 | Cancellation | Book L001 on 21 January 2027; No | Cancelled; no booking created | 03_booking_cancelled.png |
| N1 | Invalid permit location | Check permit status for location L999 | No matching permit records found | 07_invalid_permit_location.png |
| N2 | Invalid availability location | Is location L999 available on 25 January 2027? | Location ID not found; success=false | 08_invalid_availability_location.png |

## Test execution notes
These are manual tests demonstrated in the deployed Streamlit UI. Automated unit tests are separate. Record the date, application version/commit, and any rerun after future code changes. Do not claim a test passed unless the corresponding output is observed.
