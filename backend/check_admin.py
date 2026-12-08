"""Test admin CRUD without modifying the real product or feedback files."""
import json
import io
import os
import shutil
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    product_file = Path(directory) / "products.json"
    shutil.copyfile(Path(__file__).with_name("products.json"), product_file)
    os.environ["DOPAMI_CATALOG_FILE"] = str(product_file)
    os.environ["TEAM_DATA_FILE"] = str(Path(directory) / "entries.json")
    os.environ["DOPAMI_IMAGE_DIR"] = str(Path(directory) / "images")
    os.environ["DOPAMI_ADMIN_PASSWORD"] = "test-only-password"
    from app import app

    client = app.test_client()
    def token():
        with client.session_transaction() as session:
            return session["csrf"]

    def check(message, condition):
        assert condition, message
        print("PASS", message)

    check("Customers see the storefront", client.get("/").status_code == 200)
    check("Unauthenticated admin access is blocked", client.get("/admin").status_code == 302)
    check("Unauthenticated direct admin template access is blocked", client.get("/admin.html").status_code == 404)
    check("Unauthenticated catalog modification is blocked", client.post("/admin/products/1/delete").status_code == 302)
    client.get("/admin/login")
    check("Wrong password rejected", client.post("/admin/login", data=dict(csrf=token(), password="wrong")).status_code == 403)
    check("Admin login succeeds", client.post("/admin/login", data=dict(csrf=token(), password="test-only-password")).status_code == 302)
    check("Admin dashboard loads", client.get("/admin").status_code == 200)
    data = dict(name="Demo test item", category="Accessories", price="12.50", description="A demo item", image="")
    check("Missing CSRF token rejected", client.post("/admin/products/new", data=data).status_code == 400)
    data["csrf"] = token()
    check("Admin creates a product", client.post("/admin/products/new", data=data).status_code == 302)
    products = json.loads(product_file.read_text())
    added = next(p for p in products if p["name"] == data["name"])
    product_id = added["id"]
    check("Product is saved and appears in the storefront", added["cents"] == 1250 and b"Demo test item" in client.get("/").data)
    check("Cart receives updated product catalog", b"Demo test item" in client.get("/cart.html").data)
    original_photo = Path(__file__).parent / "static" / "images" / "strawberry-plush.jpg"
    check("Admin can upload a product photo",
          client.post(f"/admin/products/{product_id}/edit", data={**data, "photo": (io.BytesIO(original_photo.read_bytes()), "photo.jpg")}).status_code == 302)
    uploaded = next(p for p in json.loads(product_file.read_text()) if p["id"] == product_id)["image"]
    check("Uploaded photo is saved", (Path(directory) / "images" / uploaded).is_file())
    check("Non-image upload rejected",
          client.post(f"/admin/products/{product_id}/edit", data={**data, "photo": (io.BytesIO(b"not a photo"), "fake.jpg")}).status_code == 400)
    data.update(name="Edited test item", price="14.00", image=uploaded)
    check("Admin edits a product", client.post(f"/admin/products/{product_id}/edit", data=data).status_code == 302)
    check("New name and price appear in the storefront", b"Edited test item" in client.get("/").data and b"$14.00" in client.get("/").data)
    checkout = client.post("/order", data=dict(name="Demo Customer", cart=json.dumps({product_id: 2})))
    check("Checkout uses updated catalog price", checkout.status_code == 200 and b"$28.00" in checkout.data)
    check("Admin removes the product", client.post(f"/admin/products/{product_id}/delete", data=dict(csrf=token())).status_code == 302)
    check("Removed product no longer displayed", b"Edited test item" not in client.get("/").data)
    check("Deleted product rejected at checkout", client.post("/order", data=dict(name="Demo Customer", cart=json.dumps({product_id: 1}))).status_code == 400)
    client.post("/admin/logout", data=dict(csrf=token()))
    check("Logout closes admin access", client.get("/admin").status_code == 302)
    print("\n21 / 21 admin and storefront checks passed")
