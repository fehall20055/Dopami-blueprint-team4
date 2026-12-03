# Dopami — CSDP 232 Team Activity 5

Dopami is a student-project demo site with a customer feedback form.

## Windows PowerShell
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 then submit feedback. Visit http://127.0.0.1:5000/entries to view saved entries.

Stop Flask with Ctrl+C; then run `python check_team.py` to see the 4 checks.

**Important:** The `/entries` page is public in this classroom demo; don't enter real personal data or deploy publicly without access controls.

For R1–R5, take screenshots from your actual running local site and paste them into the worksheet. Each team member must write their own exit ticket without AI.
