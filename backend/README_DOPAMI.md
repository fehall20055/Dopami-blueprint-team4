# Dopami

**CSDP 232 – Internet Programming | Group 4**

## Project Overview

Dopami is an online storefront prototype designed to provide an enjoyable shopping experience for customers. The website features lifestyle products, a shopping bag, simulated checkout, and a customer feedback form. It also includes a separate administrative dashboard for managing the product catalog.

## Website Features

### Customer View

- Browse products with images, descriptions, and prices.
- Filter products by category.
- Add products to the shopping bag, adjust quantities, and remove items.
- Complete a simulated checkout and view an order confirmation.
- Submit feedback through the website.

### Administrator View

- Sign in to a password-protected dashboard.
- View, add, edit, and delete products.
- Upload product images.
- Update the product catalog, with the changes reflected on the customer storefront.

## Technologies Used

| Technology | Purpose |
| --- | --- |
| HTML and CSS | Website structure, layout, and styling |
| JavaScript | Product filtering and shopping bag functionality |
| Python and Flask | Application routes, form processing, checkout, and administrator access |
| JSON | Product catalog and feedback storage |
| Git and GitHub | Version control and team collaboration |

## Project Structure

- `app.py` – Flask application and routes.
- `catalog.py` – Product catalog management.
- `models.py` – Feedback storage.
- `products.json` – Product information.
- `templates/` – Customer and administrator web pages.
- `static/` – Stylesheets, JavaScript, and product images.
- `data/entries.json` – Saved customer feedback.
- `check_team.py` and `check_admin.py` – Automated functionality tests.

## Running the Website

From the repository root, run the following commands in Windows PowerShell:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DOPAMI_ADMIN_PASSWORD = Read-Host "Demo admin password"
.\.venv\Scripts\python.exe app.py
```

| Page | Local URL |
| --- | --- |
| Customer storefront | http://127.0.0.1:5000/ |
| Admin dashboard | http://127.0.0.1:5000/admin |
| Saved feedback | http://127.0.0.1:5000/entries |

## Testing

The final version was tested using the following automated checks:

```powershell
.\.venv\Scripts\python.exe check_team.py
.\.venv\Scripts\python.exe check_admin.py
```

| Test | Result |
| --- | --- |
| Team Activity 5 functionality | 4/4 passed |
| Administrator and storefront functionality | 21/21 passed |
| Total | 25/25 passed |

## Project Documentation

- [UML Use Case Diagram](../docs/Dopami_Use_Case_Diagram.svg)
- [Final Project Presentation](../presentations/Dopami_Final_Presentation_Updated.pptx)

## Project Scope

Dopami is a classroom prototype. Checkout is simulated, and product images are AI-generated concept visuals. The application is intended for local demonstration with sample data rather than live payments or public deployment.
