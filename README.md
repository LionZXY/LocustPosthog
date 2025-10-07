# PostHog Batch Load Test

Locust project for stress and soak testing [PostHog](https://posthog.com) via its `/batch/` ingestion endpoint.

## Setup

1. Create a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and configure:
   - `POSTHOG_PROJECT_API_KEY` – project API key (Project settings → API keys).
   - `POSTHOG_HOST` – PostHog base URL (defaults to `https://app.posthog.com`).
   - Optional tuning variables documented in `.env.example` and below.

## Running Locust

Interactive web UI:

```bash
locust --host "$POSTHOG_HOST"
```

Headless run example:

```bash
locust --headless --users 20 --spawn-rate 5 --run-time 10m --host "$POSTHOG_HOST"
```

Locust will hit `POSTHOG_BATCH_ENDPOINT` (default `/batch/`) with JSON payloads shaped like:

```json
{
  "api_key": "phc_xxx",
  "batch": [
    {
      "event": "load_test.signup",
      "properties": {
        "distinct_id": "locust_1234_0",
        "$lib": "locust",
        "environment": "load",
        "load_test": true,
        "revenue": 42.42
      },
      "timestamp": "2024-02-29T12:34:56.789000+00:00"
    }
  ]
}
```

## Configuration

Environment variables (can be set in `.env`):

- `POSTHOG_HOST`: Base URL for PostHog (default `https://app.posthog.com`).
- `POSTHOG_BATCH_ENDPOINT`: Relative path to the batch endpoint (default `/batch/`).
- `POSTHOG_PROJECT_API_KEY`: **Required** project (public) API key.
- `POSTHOG_EVENT_PREFIX`: Prefix for generated event names (default `load_test`).
- `POSTHOG_ENVIRONMENT`: Value written to the `environment` property (default `load`).
- `POSTHOG_DISTINCT_ID`: If set, reuses a fixed distinct id across all requests.
- `POSTHOG_BATCH_SIZE`: Number of events per batch payload (default `5`).
- `POSTHOG_WAIT_MIN_S` / `POSTHOG_WAIT_MAX_S`: Min/max wait time between tasks (defaults `0.25` and `1.0` seconds respectively).

## Notes

- Locust metrics will flag responses with non-200 status codes or invalid JSON bodies as failures.
- Adjust users, spawn rate, run time, and batch size to simulate your expected throughput.
