# HTTP Server from Scratch

A small HTTP server written in Python with raw TCP sockets, without a web framework. It handles request parsing, routing, static files, error pages and request logging, and runs in Docker.

## Running

With Docker Compose:

```bash
docker compose up --build
```

Or directly with Python 3, without any dependencies:

```bash
python server.py
```

The server listens on http://localhost:8080.

## Routes

| Method | Path | Response |
|---|---|---|
| `GET` | `/` | Home page |
| `GET` | `/api/hello` | JSON greeting |
| `POST` | `/api/echo` | Returns the request body as JSON |
| `GET` | `/admin` | Sample admin page |
| `GET` | `/static/<file>` | Static files |

Example:

```bash
curl -X POST http://localhost:8080/api/echo -d '{"message": "hello"}'
```

## Project structure

```
server.py             socket server, request parsing and routing
routes/handlers.py    route handlers
static/               static files
```

This is a learning project. It has no authentication, HTTPS or path validation and should not be exposed to the internet.

## License

[MIT](LICENCE)
