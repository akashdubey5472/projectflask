# Flask Routing and HTTP Methods Demo

A small educational Flask project demonstrating URL routes, dynamic path parameters, arithmetic route handlers, and handling different HTTP methods.

## Requirements

- Python 3.9 or newer
- Flask

## Run locally

From the repository root:

```bash
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install Flask and start the main app:

```bash
python -m pip install Flask
flask --app flaskproject.hello run --debug
```

The server runs at [http://127.0.0.1:5000](http://127.0.0.1:5000).

To run the separate HTTP-method example instead:

```bash
flask --app flaskproject.methods run --debug
```

## Example routes

The main app in `flaskproject/hello.py` includes:

| Route | Purpose |
| --- | --- |
| `/` | Returns a basic greeting |
| `/xyz` | Returns a static response |
| `/greet/<name>` | Demonstrates a string path parameter |
| `/add/<num1>+<num2>` | Adds integer path parameters |
| `/sub/<num1>-<num2>` | Subtracts integer path parameters |
| `/mul/<num1>*<num2>` | Multiplies integer path parameters |
| `/div/<num1>/<num2>` | Divides integer path parameters |
| `/path/<path:subpath>` | Demonstrates Flask's path converter |
| `/hello` | Returns a message for GET, POST, PUT, and DELETE requests |

For example, open `/add/8+3` in a browser to see the route return the sum.

## Source files

- `flaskproject/hello.py` — routes and path converter examples
- `flaskproject/methods.py` — a smaller GET and POST example
- `flaskproject/escape.py` and `flaskproject/variable.py` — currently empty placeholders

## Development note

The `/json` handler in `hello.py` currently calls `jsonify` without importing it. Add `jsonify` to the Flask imports before using that endpoint.

This is a learning example. The development server and debug mode are not intended for production deployment.
