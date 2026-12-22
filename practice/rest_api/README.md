
# REST API Fundamentals — Local Practice

## Purpose

This exercise establishes the technical foundation for evaluating
live customer feedback APIs and developing reliable data ingestion workflows.

## Scope

A local mock API is used to simulate customer review retrieval
without accessing external platforms or real customer data.

## Implemented Features

- HTTP GET requests
- Query parameter handling
- HTTP request and response headers
- HTTP status code inspection
- Exception handling
- JSON parsing and field extraction
- Duplicate and missing-value detection
- Rating validation
- Pandas DataFrame conversion
- Bearer token authentication testing

## Files

- `mock_server.py`: Local HTTP API with synthetic review records.
- `api_basics.py`: Client-side API requests and validation experiments.

## How to Run

Start the local API server:

```bash
python practice/rest_api/mock_server.py
```

In a separate terminal, run the API client:

```bash
python practice/rest_api/api_basics.py
```

## Limitations

All review records and authentication tokens are synthetic.
These exercises demonstrate technical readiness only and do not
establish the feasibility, reliability, or commercial usage rights
of any external data source.
