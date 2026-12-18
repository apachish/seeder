# BizFaker

Demo-data web service (FastAPI + Faker) for the BizSeed WordPress plugin.

    pip install -r requirements.txt
    uvicorn app:app --host 0.0.0.0 --port 8000
    # or: docker build -t bizfaker . && docker run -p 8000:8000 -e BIZFAKER_KEY=secret bizfaker

Docs (try it in the browser): http://localhost:8000/docs

| Endpoint | Example |
|---|---|
| `/v1/categories` | `?business=jewelry&count=7&langs=fa,ar,en,hy` |
| `/v1/products` | `?count=24&categories=7&langs=fa,ar,en,hy&min=1000000&max=30000000&seed=1&offset=0` |
| `/v1/reviews` | `?count=10&lang=fa&seed=1` |
| `/v1/customers` | `?count=10&lang=hy&seed=1` |

The same `seed` always returns the same data. Set `BIZFAKER_KEY` to require an `X-API-Key` header.
To add a business type, copy the `jewelry` entry in `presets.py`.
