# Fraud Engine

This service is designed to detect fraudulent transactions based on amount and time of transaction. Each transaction gets a flag based on the triggers. Statuses explain why a transaction was flagged.

## Rules

- Detects when a transaction is larger than 10 000
- Detects when a transaction is just below 10 000 and above 9000
- Checks the time on each transaction (between midnight and 6AM gets flagged) and if the amount is 5000 or more

The flag is the number of rules a transaction triggered, and the status lists the reason for each one.

## Requirements

Docker or Python 3.x

## Build and run with Docker

Build the image:

```
docker build -t fraud-engine .
```

Run it:

```
docker run -p 8000:8000 fraud-engine
```

Then open http://127.0.0.1:8000/docs in a browser. The data is stored in a SQLite file inside the container, so it is cleared when the container is removed.

## Run without Docker

```
python3 -m pip install -r requirements.txt
python3 -m uvicorn api:app --reload
```

## Using the tests

```
python3 -m pytest
```

## Using the API

- `POST /transactions` takes a transaction (`id`, `amount`, `time`), runs the rules, saves it and returns it with its flag and status.
- `GET /transactions` returns every saved transaction.
- `GET /flagged` returns only the transactions with a flag above 0.

Example request body:

```json
{
  "id": "1234",
  "amount": 15000,
  "time": "0029"
}
```

Input is validated: the amount must be greater than 0, and the time must be four digits between 0000 and 2359. Anything else is rejected with a 422 error.

## Background

This project was built for the software engineer assessment.