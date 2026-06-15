# 🔧 Mechanic Shop API

A REST API for a mechanic shop, built with **Flask** using the **Application Factory
Pattern** and **Blueprints**. Data is modeled with **SQLAlchemy** and
serialized/validated with **Marshmallow**.

## 🧱 Structure

```
mechanic_shop_api/
├── app/
│   ├── __init__.py              # create_app() — the Application Factory
│   ├── models.py                # Customer, Mechanic, ServiceTicket + junction table
│   ├── extensions.py            # Marshmallow instance
│   └── blueprints/
│       ├── customer/            # __init__.py, routes.py, schemas.py
│       ├── mechanic/            # __init__.py, routes.py, schemas.py
│       └── service_ticket/      # __init__.py, routes.py, schemas.py
├── config.py                    # configuration (database URI, etc.)
├── flask_app.py                 # entry point
├── requirements.txt
└── mechanic_shop_api.postman_collection.json
```

## 🗃️ Models

- **Customer** — `id, name, email, phone`; has many service tickets.
- **Mechanic** — `id, name, email, phone, salary`; works on many tickets (many-to-many).
- **ServiceTicket** — `id, VIN, service_date, service_desc, customer_id`; belongs to one
  customer and has many mechanics (many-to-many through the `service_mechanics` table).

## 🚀 Setup & run

> Requires **Python 3.10+**.

```bash
# 1. (Recommended) create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python flask_app.py
```

The API starts at **http://127.0.0.1:5000**. On first run it creates a local SQLite
database file (`mechanic_shop.db`) automatically — no database server needed.

> **Using MySQL instead?** Open `config.py`, comment the SQLite line, and uncomment the
> MySQL line (set your password). Create the database first: `CREATE DATABASE mechanic_shop;`

## 📡 Endpoints

### Customers — prefix `/customers`
| Method | Route            | Description            |
| ------ | ---------------- | ---------------------- |
| POST   | `/`              | Create a customer      |
| GET    | `/`              | Get all customers      |
| GET    | `/<id>`          | Get one customer       |
| PUT    | `/<id>`          | Update a customer      |
| DELETE | `/<id>`          | Delete a customer      |

### Mechanics — prefix `/mechanics`
| Method | Route            | Description            |
| ------ | ---------------- | ---------------------- |
| POST   | `/`              | Create a mechanic      |
| GET    | `/`              | Get all mechanics      |
| PUT    | `/<id>`          | Update a mechanic      |
| DELETE | `/<id>`          | Delete a mechanic      |

### Service Tickets — prefix `/service-tickets`
| Method | Route                                        | Description                     |
| ------ | -------------------------------------------- | ------------------------------- |
| POST   | `/`                                          | Create a service ticket         |
| GET    | `/`                                          | Get all service tickets         |
| PUT    | `/<ticket_id>/assign-mechanic/<mechanic_id>` | Assign a mechanic to a ticket   |
| PUT    | `/<ticket_id>/remove-mechanic/<mechanic_id>` | Remove a mechanic from a ticket |

### Example bodies

Create a customer:
```json
{ "name": "Ana Lopez", "email": "ana@example.com", "phone": "555-1234" }
```

Create a mechanic:
```json
{ "name": "Carlos Ruiz", "email": "carlos@taller.com", "phone": "555-9999", "salary": 48000 }
```

Create a service ticket:
```json
{ "VIN": "1HGCM82633A004352", "service_date": "2026-06-14", "service_desc": "Oil change", "customer_id": 1 }
```

## 🧪 Postman

Import `mechanic_shop_api.postman_collection.json` into Postman to test every endpoint.
The collection uses a `base_url` variable set to `http://127.0.0.1:5000`.

A typical test flow:
1. Create a customer → Create a mechanic → Create a service ticket (with `customer_id`).
2. Assign the mechanic to the ticket, then GET all tickets to see it listed.
3. Remove the mechanic, then GET again to confirm it was removed.
