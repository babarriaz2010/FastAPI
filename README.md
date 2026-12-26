# FastAPI — REST API Fundamentals

A lightweight REST API demonstrating path parameters, dictionary-based lookups and JSON responses using FastAPI.

## Setup

Use Python 3.10 or newer. From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install "fastapi[standard]"
.\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Open the interactive API documentation at http://127.0.0.1:8000/docs.

## Endpoints

| Method | Endpoint | Example |
| --- | --- | --- |
| GET | `/hello/{name}` | `/hello/Ali` |
| GET | `/get_items/{cuisine}` | `/get_items/italian` |
| GET | `/get_coupons/{code}` | `/get_coupons/SAVE10` |

Supported cuisines: Pakistani, Italian, Mexican and Japanese.

Supported sample coupon codes: SAVE10, SAVE20 and SAVE30.

## Example

```powershell
curl.exe http://127.0.0.1:8000/hello/Ali
```

```json
{"message":"Hello, Ali!"}
```

## Project structure

- `app.py`: FastAPI application and all three route handlers.

## Limitations

Data is hardcoded, not persisted. Invalid cuisine and coupon lookups currently return an error object with HTTP 200 instead of an appropriate error status. This project is designed for practicing REST API fundamentals.
