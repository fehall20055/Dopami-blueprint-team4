"""
Team Activity 5 - Make Your Website's Form Work
Flask runs YOUR team's website and saves what people send with your form.

Run:    python app.py        then open http://127.0.0.1:5000
Check:  python check_team.py

AI rule: you may use AI to help with TODO 1-2. Add the comment
# AI-assisted: <tool name>  above any route that AI helped write.
"""
from flask import Flask, render_template, request, abort
from jinja2 import TemplateNotFound
import models
import json
from pathlib import Path
from uuid import uuid4
PRODUCTS = json.loads(Path(__file__).with_name("products.json").read_text(encoding="utf-8"))

# static_url_path="" lets your pages keep links such as "css/style.css"
app = Flask(__name__, static_folder="static", static_url_path="")


# ---------------- Supplied: show your own pages (no changes) ----------------
@app.route("/")
def home():
    return render_template("index.html", products=PRODUCTS)


@app.route("/<page>.html")
def page(page):
    try:
        return render_template(page + ".html")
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
        for key, qty in cart.items():
            product = next((p for p in PRODUCTS if str(p['id']) == key), None)
            if product is None or type(qty) is not int or not 1 <= qty <= 99: raise ValueError()
            items.append(dict(name=product['name'], qty=qty, subtotal=product['cents']*qty))
        if not items or not request.form.get('name','').strip(): raise ValueError()
    except (ValueError, TypeError):
        return 'Invalid or empty order. Return to the cart.', 400
    return render_template('order_confirmation.html', items=items, total=sum(i['subtotal'] for i in items), order_id=uuid4().hex[:8].upper(), name=request.form['name'])

if __name__ == "__main__":
    app.run(debug=True)
