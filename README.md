# RevoShop Backend

RevoShop e-commerce backend: PostgreSQL schema (Checkpoint 1) + Flask REST API with SQLAlchemy (Checkpoint 2).

## Struktur Tabel

| Tabel | Deskripsi |
|---|---|
| users | Data akun pengguna |
| categories | Kategori produk |
| products | Produk toko, terhubung ke kategori |
| orders | Order yang dibuat pengguna |
| order_items | Association table orders dan products (many-to-many) |

## Struktur Project

```
revoshop-db/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── order_items.py
│   └── routes/
│       ├── __init__.py
│       ├── products.py
│       └── auth.py
├── migrations/
├── schema.sql
├── seed.sql
├── queries.sql
├── run.py
└── requirements.txt
```

## Setup Lokal

### 1. Clone repo dan install dependencies

```bash
git clone https://github.com/millenchen/RevoShop_db.git
cd RevoShop_db
pip install -r requirements.txt
```

### 2. Buat file .env

```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost/revoshop_db
```

### 3. Buat database di pgAdmin

Buka pgAdmin → klik kanan Databases → Create → Database → nama: `revoshop_db`

### 4. Jalankan migration

```bash
export FLASK_APP=run.py
python3 -m flask db upgrade
```

### 5. Jalankan Flask app

```bash
python3 -m flask run
```

App berjalan di `http://127.0.0.1:5000`

## API Endpoints

| Method | Endpoint | Deskripsi |
|---|---|---|
| GET | /products | Ambil semua produk (hardcoded) |
| GET | /products/\<id\> | Ambil produk by ID |
| POST | /register | Daftarkan user baru |
| GET | /users/\<id\> | Ambil user by ID |

## ERD

![ERD](ERD.png)
