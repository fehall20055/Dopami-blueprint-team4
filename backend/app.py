"""
Team Activity 5 - Make Your Website's Form Work
Flask runs YOUR team's website and saves what people send with your form.

Run:    python app.py        then open http://127.0.0.1:5000
Check:  python check_team.py

AI rule: you may use AI to help with TODO 1-2. Add the comment
# AI-assisted: <tool name>  above any route that AI helped write.
"""
from flask import Flask, render_template, request, abort, redirect, url_for, session, flash
from jinja2 import TemplateNotFound
import models
import json
import os
import secrets
from functools import wraps
from hmac import compare_digest
import catalog
from pathlib import Path
from uuid import uuid4


# static_url_path="" lets your pages keep links such as "css/style.css"
app = Flask(__name__, static_folder="static", static_url_path="")
app.config.update(SECRET_KEY=os.environ.get("DOPAMI_SECRET_KEY") or secrets.token_hex(32),
                  SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax", MAX_CONTENT_LENGTH=6 * 1024 * 1024)
IMAGE_DIR = Path(os.environ.get("DOPAMI_IMAGE_DIR", Path(__file__).parent / "static" / "images"))

def image_names():
    return sorted(p.name for p in IMAGE_DIR.iterdir()
                  if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}) if IMAGE_DIR.exists() else []

def upload_photo(photo):
    """Save a small JPEG/PNG/WebP under a generated filename (classroom demo)."""
    contents = photo.stream.read(5 * 1024 * 1024 + 1)
    if len(contents) > 5 * 1024 * 1024:
        raise ValueError("Choose a photo smaller than 5 MB.")
    if contents.startswith(b"\xff\xd8\xff") and contents.endswith(b"\xff\xd9"):
        suffix = ".jpg"
    elif contents.startswith(b"\x89PNG\r\n\x1a\n"):
        suffix = ".png"
    elif contents[:4] == b"RIFF" and contents[8:12] == b"WEBP":
        suffix = ".webp"
    else:
        raise ValueError("Upload a JPEG, PNG or WebP image.")
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    filename = uuid4().hex + suffix
    (IMAGE_DIR / filename).write_bytes(contents)
    return filename

def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]

app.jinja_env.globals["csrf_token"] = csrf_token

def validate_csrf():
    if not compare_digest(request.form.get("csrf", "").encode(), session.get("csrf", "missing").encode()):
        abort(400)

def admin_required(fn):
    @wraps(fn)
    def guarded(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("admin_login"))
        return fn(*args, **kwargs)
    return guarded


# ---------------- Supplied: show your own pages (no changes) ----------------
@app.route("/")
def home():
    return render_template("index.html", products=catalog.get_products(), categories=catalog.CATEGORIES)


@app.route("/<page>.html")
def page(page):
    if page == "index":
        return home()
    if page not in {"cart", "checkout", "sample_form"}:
        abort(404)
    try:
        return render_template(page + ".html", products=catalog.get_products())
    except TemplateNotFound:
        abort(404)


# ---------------- TODO 1: receive and save the form ----------------
# Your form sends its data here:  <form action="/submit" method="post">
# AI-assisted: ChatGPT
@app.route("/submit", methods=["POST"])
def submit():
    # TODO 1: replace the line below with these three lines:
    #     entry = request.form.to_dict()
    #     models.save_entry(entry)
    #     return render_template("thanks.html", entry=entry)
    entry = request.form.to_dict()
    models.save_entry(entry)
    return render_template("thanks.html", entry=entry)


# ---------------- TODO 2: show everything that was sent ----------------
# AI-assisted: ChatGPT
@app.route("/entries")
def entries():
    # TODO 2: replace the line below with:
    #     return render_template("entries.html", entries=models.get_entries())
    return render_template("entries.html", entries=models.get_entries())


# AI-assisted: ChatGPT — simulated checkout, prices verified on server
@app.route('/order', methods=['POST'])
def order():
    try:
        cart = json.loads(request.form.get('cart', '{}'))
        if not isinstance(cart, dict): raise ValueError()
        items = []
        products = catalog.get_products()
        for key, qty in cart.items():
            product = next((p for p in products if str(p['id']) == key), None)
            if product is None or type(qty) is not int or not 1 <= qty <= 99: raise ValueError()
            items.append(dict(name=product['name'], qty=qty, subtotal=product['cents']*qty))
        if not items or not request.form.get('name','').strip(): raise ValueError()
    except (ValueError, TypeError):
        return 'Invalid or empty order. Return to the cart.', 400
    return render_template('order_confirmation.html', items=items, total=sum(i['subtotal'] for i in items), order_id=uuid4().hex[:8].upper(), name=request.form['name'], products=products)

# AI-assisted: ChatGPT — separate, password-protected admin view
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if session.get("admin"):
        return redirect(url_for("admin_dashboard"))
    if request.method == "POST":
        validate_csrf()
        password = os.environ.get("DOPAMI_ADMIN_PASSWORD")
        if not password:
            return render_template("admin_login.html", error="Admin password is not configured. See the README."), 503
        if compare_digest(request.form.get("password", "").encode(), password.encode()):
            session.clear()
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))
        return render_template("admin_login.html", error="Incorrect admin password."), 403
    return render_template("admin_login.html")

# AI-assisted: ChatGPT
@app.post("/admin/logout")
@admin_required
def admin_logout():
    validate_csrf()
    session.clear()
    return redirect(url_for("home"))

# AI-assisted: ChatGPT
@app.get("/admin")
@admin_required
def admin_dashboard():
    return render_template("admin.html", products=catalog.get_products())

# AI-assisted: ChatGPT
@app.route("/admin/products/new", methods=["GET", "POST"])
@admin_required
def admin_add():
    return admin_edit()

# AI-assisted: ChatGPT
@app.route("/admin/products/<product_id>/edit", methods=["GET", "POST"])
@admin_required
def admin_edit(product_id=None):
    with catalog.LOCK:
        products = catalog.get_products()
        product = next((item for item in products if str(item["id"]) == product_id), None)
        if product_id is not None and product is None:
            abort(404)
        if request.method == "POST":
            validate_csrf()
            try:
                fields = catalog.product_fields(request.form, image_names())
                upload = request.files.get("photo")
                if upload and upload.filename:
                    fields["image"] = upload_photo(upload)
            except ValueError as error:
                return render_template("admin_product.html", product=product, categories=catalog.CATEGORIES,
                                       images=image_names(), error=str(error), form=request.form), 400
            if product is None:
                products.append(dict(id=uuid4().hex, **fields))
            else:
                product.update(fields)
            catalog.save_products(products)
            flash("Product saved. The storefront now shows the updated catalog.")
            return redirect(url_for("admin_dashboard"))
    return render_template("admin_product.html", product=product, categories=catalog.CATEGORIES, images=image_names())

# AI-assisted: ChatGPT
@app.post("/admin/products/<product_id>/delete")
@admin_required
def admin_delete(product_id):
    validate_csrf()
    with catalog.LOCK:
        products = catalog.get_products()
        remaining = [p for p in products if str(p["id"]) != product_id]
        if len(remaining) == len(products):
            abort(404)
        catalog.save_products(remaining)
    flash("Product removed from the storefront.")
    return redirect(url_for("admin_dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
