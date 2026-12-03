# Team Activity 5: Make Your Website's Form Work

Flask runs **your team's own website** and saves what people send with **your form**.

## Run it
```
cd backend
python -m venv .venv
.venv\Scripts\activate          (Windows)   |   source .venv/bin/activate   (Mac)
pip install -r requirements.txt
python app.py                   then open http://127.0.0.1:5000
python check_team.py            goal: 4 / 4
```

## Steps
| Step | Do this | Code? |
|---|---|---|
| 2 | Your `.html` pages → `templates/`. Your `css`, `js`, `images` folders → `static/` | No |
| 3 | In your form: `<form action="/submit" method="post">`, and every input has a `name` | No (HTML) |
| 4 | TODO 1 in `app.py`: save the form, show `thanks.html` | 3 lines |
| 5 | TODO 2 in `app.py`: show all entries at `/entries` | 1 line |

No form yet? Copy the one in `templates/sample_form.html`.
Saved entries go to `data/entries.json`.
