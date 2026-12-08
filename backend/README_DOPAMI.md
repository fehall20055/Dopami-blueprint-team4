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

## Final submission — December 11: product photos and Admin actor

The customer storefront and the separate admin view share a single product catalog
(`products.json`). Demo catalog photography is AI-generated concept imagery, not
photographs of real inventory.

### Admin setup (Windows PowerShell, from backend)
```powershell
$env:DOPAMI_ADMIN_PASSWORD = Read-Host "Choose your demo admin password"
python app.py
```
Visit http://127.0.0.1:5000/admin and enter the password you chose. The
password is not committed to Git. On macOS/Linux, use
`export DOPAMI_ADMIN_PASSWORD='your-own-demo-password'` before starting Flask.

- Customers can shop without signing in; the admin has a separate protected dashboard.
- Admin can add, edit and delete products. The saved JSON catalog is used by
  the storefront, shopping bag and server-side checkout.
- Choose existing images or upload a new JPEG, PNG or WebP image in the product form.
- Sign out when finished. Use dummy data only. This is a local classroom
  prototype, not a production e-commerce or authentication system.

### Revised diagram and verification
Open `docs/Dopami_Use_Case_Diagram.svg` from the repository root for the
corrected UML diagram showing both the Customer and Admin actors. Replace the old
use case slide/diagram in submission materials with the new diagram.

Run these checks in `backend`:
```
python check_team.py
python check_admin.py
```
The tests use temporary JSON files, so no real catalog or feedback is modified.
