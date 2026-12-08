# System Architecture — Group 72

## Request flow

1. **Streamlit UI (`app.py`)** collects user input and renders text, tables, forms and booking history.
2. **NLP and dialogue manager (`nlp_engine.py`)** detects intent, extracts location/date entities, and routes requests.
3. **Conversation memory (`memory.py`)** stores session context such as city, location type, selected locations, date and pending booking.
4. **Business logic (`backend.py`)** validates date, location, availability, permit approval and validity, restrictions, and booking creation.
5. **Persistence (`database.py`)** reads and writes SQLite tables: `locations`, `permits`, and `bookings`.
6. **Response** is returned to Streamlit for display.

## Technology choices

| Layer | Technology | Rationale |
|---|---|---|
| UI | Streamlit | Rapid Python-based interactive prototype |
| NLP | Rule-based Python | Transparent, lightweight intent/entity handling for a bounded domain |
| Memory | Streamlit session state + Python dictionary | Supports multi-turn references within a session |
| Business logic | Python | Keeps booking and permit rules separate from UI |
| Storage | SQLite | Local relational persistence suitable for the synthetic prototype |

## Boundaries and limitations

- No LLM or external NLP service is integrated.
- No real government permit authority or live production calendar is connected.
- Sample data is synthetic demonstration data.
- Session memory is not durable across browser sessions.
