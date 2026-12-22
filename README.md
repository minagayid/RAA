# RAA

[Start the workspace](#local-quick-start) · [Explore local services](#local-interfaces) · [Verify the setup](#verification)

RAA is a **local-first workspace prototype** with a React interface and a FastAPI service. This release implements a deterministic chat demonstration, in-memory local notes, specialist metadata, and health checks. It does **not** yet implement the broader roadmap claims such as autonomous research, external account integrations, durable vector memory, skill marketplaces, or provider-backed model execution.

## Local quick start

RAA requires **Python 3.11+**, **Node.js 22+**, and npm. The backend and frontend run independently in development. From a new clone, use two terminals.

```bash
# terminal 1: API
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
make backend-install
make dev-backend
```

```bash
# terminal 2: web interface
make frontend-install
make dev-frontend
```

Open <http://127.0.0.1:5173>. The Vite development server proxies `/api` requests to the API at <http://127.0.0.1:8000>; visit <http://127.0.0.1:8000/docs> for the API documentation.

## Verification

```bash
make test
make lint
make build
```

The tests cover the health check, deterministic chat response, and the in-memory note round trip. They do not require external models, accounts, databases, or network access.

## Containers

Docker Compose builds a production-style local stack with the API on port 8000 and the frontend on port 7000.

```bash
cp .env.example .env
make docker
```

Open <http://127.0.0.1:7000>. The frontend forwards `/api` calls to the backend container, so browser requests remain same-origin.

## Local interfaces

| Endpoint | Purpose | Persistence |
| --- | --- | --- |
| `GET /healthz` | Service health and version | None |
| `POST /chat/send` | Reverses a supplied message as a deterministic demo | None |
| `POST /memory/remember` | Stores a note in the current process | Process-local only |
| `GET /memory/recall/{key}` | Retrieves a stored note | Process-local only |
| `GET /agents/specialists/{kind}` | Returns specialist metadata | None |

## Scope and safety

The prototype intentionally contains no browser automation, background jobs, external connector credentials, or live model calls. Add any such capability behind explicit configuration, access control, audit logging, and user-consent boundaries.

## License

See [LICENSE](LICENSE).
