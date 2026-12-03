"""
Team Activity 5 self-check.  Run:  python check_team.py
Uses a temporary file, so your real data/entries.json is not changed.
Goal: 4 / 4.
"""
import os
import re
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
tmp = os.path.join(tempfile.mkdtemp(), "entries.json")
os.environ["TEAM_DATA_FILE"] = tmp          # must be set before importing models

import app as team_app  # noqa: E402

client = team_app.app.test_client()
results = []


def check(label, ok, hint=""):
    results.append(ok)
    print(("  PASS  " if ok else "  FAIL  ") + label)
    if not ok and hint:
        print("        -> " + hint)


def read(name):
    path = os.path.join(HERE, "templates", name)
    return open(path, encoding="utf-8").read() if os.path.exists(path) else ""


print("\nTeam Activity 5 - self-check\n")

# 1. Your own website runs on Flask
check("Step 2  Your own index.html runs on Flask",
      client.get("/").status_code == 200 and "TA5-PLACEHOLDER" not in read("index.html"),
      "Put your team's index.html in templates/ (replace the starter file).")

# 2. One of your pages has a form that sends to /submit
skip = {"sample_form.html", "thanks.html", "entries.html"}
form_pages = []
for name in sorted(os.listdir(os.path.join(HERE, "templates"))):
    if name.endswith(".html") and name not in skip:
        src = read(name)
        if re.search(r'<form[^>]*action="/submit"', src) and re.search(r'<form[^>]*method="post"', src, re.I):
            form_pages.append(name)
check("Step 3  Your page has <form action=\"/submit\" method=\"post\">" + (f"  ({', '.join(form_pages)})" if form_pages else ""),
      bool(form_pages),
      "Add action=\"/submit\" method=\"post\" to the <form> tag in one of YOUR pages.")

# 3. TODO 1 - the form is saved and thanks.html is shown
sample = {"name": "Check Bot", "email": "check@example.com", "message": "Hello from check_team"}
r = client.post("/submit", data=sample)
saved = os.path.exists(tmp) and "Check Bot" in open(tmp, encoding="utf-8").read()
check("TODO 1  POST /submit saves the entry and shows the thank-you page",
      r.status_code == 200 and saved and "Check Bot" in r.get_data(as_text=True),
      "Finish TODO 1 in app.py.")

# 4. TODO 2 - /entries lists what was saved
r = client.get("/entries")
check("TODO 2  /entries shows the saved entries",
      r.status_code == 200 and "Check Bot" in r.get_data(as_text=True),
      "Finish TODO 2 in app.py (do TODO 1 first).")

print(f"\n{sum(results)} / {len(results)} checks passed\n")
