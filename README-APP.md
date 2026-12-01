# Evolving Ltd Support Portal (Viva 2)

## Run locally (Ubuntu)

```bash
cd application/web-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:15000

Health check: http://127.0.0.1:15000/health

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run with Docker

```bash
docker build -t evolving-support-portal .
docker run --rm -p 15000:15000 evolving-support-portal
```

Then open http://127.0.0.1:15000

**Demo note:** tickets are held in memory and reset when the app restarts.
