"""BizFaker: a small web service that returns clean, realistic demo data (categories, products, reviews, customers)
in Persian, Arabic, English and Armenian. Run: uvicorn app:app --host 0.0.0.0 --port 8000
Optional protection: set BIZFAKER_KEY and send it in the X-API-Key header."""
import os
import random
from typing import List, Optional

from faker import Faker
from fastapi import Depends, FastAPI, Header, HTTPException, Query

from presets import BUSINESSES, CITIES, LANGS, LOCALE, PHONE, REVIEWS

app = FastAPI(title="BizFaker", version="1.0.0")
_fakers = {}


def auth(x_api_key: Optional[str] = Header(default=None)):
    key = os.environ.get("BIZFAKER_KEY")
    if key and x_api_key != key:
        raise HTTPException(status_code=401, detail="invalid or missing X-API-Key")


def faker_for(lang: str) -> Faker:
    if lang not in _fakers:
        _fakers[lang] = Faker(LOCALE[lang])
    return _fakers[lang]


def parse_langs(lang: str, langs: Optional[str]) -> List[str]:
    out = [x.strip() for x in (langs or lang).split(",") if x.strip()]
    bad = [x for x in out if x not in LANGS]
    if bad or not out:
        raise HTTPException(status_code=422, detail=f"lang must be one of {list(LANGS)}")
    return out


def business(name: str) -> dict:
    if name not in BUSINESSES:
        raise HTTPException(status_code=404, detail=f"unknown business, available: {list(BUSINESSES)}")
    return BUSINESSES[name]


@app.get("/health")
def health():
    return {"ok": True, "businesses": list(BUSINESSES), "langs": list(LANGS)}


@app.get("/v1/categories", dependencies=[Depends(auth)])
def categories(business_name: str = Query("jewelry", alias="business"), count: int = Query(7, ge=1, le=200),
               lang: str = "en", langs: Optional[str] = None):
    b, ls = business(business_name), parse_langs(lang, langs)
    keys = list(b["cats"])
    items = []
    for c in range(count):
        key, cycle = keys[c % len(keys)], c // len(keys)
        suffix = f" {cycle + 1}" if cycle else ""
        items.append({
            "index": c, "key": key, "slug": key + (f"-{cycle + 1}" if cycle else ""),
            "image_query": b["cats"][key]["q"],
            "translations": {l: {"name": b["cats"][key]["p"][l] + suffix} for l in ls},
        })
    return {"count": len(items), "items": items}


@app.get("/v1/products", dependencies=[Depends(auth)])
def products(business_name: str = Query("jewelry", alias="business"), count: int = Query(24, ge=1, le=2000),
             categories: int = Query(7, ge=1, le=200), lang: str = "en", langs: Optional[str] = None,
             min: int = Query(1_000_000, ge=0), max: int = Query(30_000_000, ge=0), seed: int = 1,
             offset: int = Query(0, ge=0)):
    if max < min:
        raise HTTPException(status_code=422, detail="max must be >= min")
    b, ls = business(business_name), parse_langs(lang, langs)
    keys, styles = list(b["cats"]), b["styles"]
    mag = 10 ** max_(0, len(str(max)) - 3)
    items = []
    for i in range(offset, offset + count):
        rng = random.Random(f"{seed}:{i}")  # same seed -> same data
        c = i % categories
        j = i // categories
        key = keys[c % len(keys)]
        cat = b["cats"][key]
        cycle_s = j // len(styles)
        style = styles[j % len(styles)]
        price = int(round(rng.randint(min, max) / mag) * mag)
        w0, w1 = cat["w"]
        tr = {}
        for l in ls:
            noun, st = cat["s"][l], style[l]
            name = (f"{st} {noun}" if l == "en" else f"{noun} {st}") + (f" {cycle_s + 1}" if cycle_s else "")
            tr[l] = {"name": name, "short_description": b["desc"][l], "category": cat["p"][l]}
        items.append({
            "index": i, "sku": f"AUR-{key[:3].upper()}-{1000 + i}", "category_index": c, "category_key": key,
            "price": price, "image_query": cat["q"],
            "gold": {"weight": round(rng.uniform(w0, w1), 1), "karat": 18, "making_percent": rng.randint(8, 20), "profit_percent": rng.randint(4, 10)},
            "translations": tr,
        })
    return {"count": len(items), "items": items}


def max_(a, b):  # `max` is shadowed by the query parameter above
    return a if a > b else b


@app.get("/v1/reviews", dependencies=[Depends(auth)])
def reviews(count: int = Query(10, ge=1, le=500), lang: str = "en", seed: int = 1):
    ls = parse_langs(lang, None)[0]
    fk = faker_for(ls)
    fk.seed_instance(seed)
    rng = random.Random(seed)
    out = []
    for i in range(count):
        rating = rng.choices([5, 4, 3, 2, 1], weights=[60, 25, 10, 3, 2])[0]
        tone = "pos" if rating >= 4 else "mid" if rating == 3 else "neg"
        out.append({
            "author": f"{fk.first_name()} {fk.last_name()}", "rating": rating, "verified": rng.random() < 0.85,
            "content": rng.choice(REVIEWS[tone][ls]),
            "date": fk.date_time_between(start_date="-1y", end_date="now").isoformat(),
        })
    return {"count": len(out), "items": out}


def address(ls, fk, rng):
    if ls == "ar":  # Faker's Arabic addresses mix scripts, so build a clean one
        return f"{rng.randint(1, 400)} شارع {fk.last_name()}"
    return fk.street_address()


@app.get("/v1/customers", dependencies=[Depends(auth)])
def customers(count: int = Query(10, ge=1, le=500), lang: str = "en", seed: int = 1):
    ls = parse_langs(lang, None)[0]
    fk, en = faker_for(ls), faker_for("en")
    fk.seed_instance(seed)
    en.seed_instance(seed)
    rng = random.Random(seed)
    out = []
    for _ in range(count):
        first, last = fk.first_name(), fk.last_name()
        out.append({"first_name": first, "last_name": last, "email": en.unique.safe_email(), "phone": fk.bothify(PHONE[ls]),
                    "city": rng.choice(CITIES[ls]), "address": address(ls, fk, rng)})
    en.unique.clear()
    return {"count": len(out), "items": out}
