"""Read and update the Dopami product catalog using a local JSON file."""
import json
import os
from pathlib import Path
from threading import RLock
from uuid import uuid4
from decimal import Decimal, InvalidOperation

CATALOG = Path(os.environ.get("DOPAMI_CATALOG_FILE", Path(__file__).with_name("products.json")))
CATEGORIES = ("Self-Care", "Accessories", "Room Decor", "Plushies")
LOCK = RLock()


def get_products():
    with LOCK:
        return json.loads(CATALOG.read_text(encoding="utf-8"))


def save_products(products):
    with LOCK:
        temporary = CATALOG.with_name(f".{CATALOG.name}.{uuid4().hex}.tmp")
        try:
            temporary.write_text(json.dumps(products, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            temporary.replace(CATALOG)
        finally:
            temporary.unlink(missing_ok=True)


def product_fields(form, image_names):
    name = form.get("name", "").strip()
    description = form.get("description", "").strip()
    category = form.get("category", "")
    photo = form.get("image", "")
    if not name or len(name) > 100 or len(description) > 500:
        raise ValueError("Enter a product name (up to 100 characters) and a description up to 500 characters.")
    if category not in CATEGORIES or (photo and photo not in image_names):
        raise ValueError("Choose a valid category and product photo.")
    try:
        price = Decimal(form.get("price", ""))
        if not price.is_finite() or not 0 < price <= Decimal("9999.99") or price.quantize(Decimal(".01")) != price:
            raise ValueError()
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a positive price with at most two decimal places.") from None
    return dict(name=name, description=description, cents=int(price * 100), category=category, image=photo,
                icon="✿", color="#f8c8dc")
