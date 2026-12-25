# RevoShop Backend

RevoShop adalah backend sistem e-commerce yang dibangun dengan Flask dan PostgreSQL, mencakup manajemen produk, kategori, order, dan autentikasi pengguna.

## Features

- Full CRUD untuk Products, Categories, dan Orders
- Register dan login user
- Relasi many-to-many antara orders dan products melalui tabel `order_items`
- Validasi input dan error handling dengan try/except
- Delete guard: produk tidak bisa dihapus jika masih ada active order
- Migration history lengkap dengan Flask-Migrate

## Technologies

- Flask
- SQLAlchemy
- Flask-Migrate
- PostgreSQL
- pgAdmin
- pytest
- python-dotenv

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
│       ├── auth.py
│       ├── products.py
│       ├── categories.py
│       └── orders.py
├── migrations/
├── tests/
│   ├── conftest.py
│   └── test_categories.py
├── schema.sql
├── seed.sql
├── queries.sql
├── run.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Cara Menjalankan Lokal

**1. Clone repo dan install dependencies**
```bash
git clone https://github.com/millenchen/RevoShop_db.git
cd RevoShop_db
pip install -r requirements.txt
```

**2. Buat file .env dari .env.example**
```bash
cp .env.example .env
```
Lalu edit `.env` dan isi nilai yang sesuai.

**3. Buat database di pgAdmin**

Buka pgAdmin → klik kanan Databases → Create → Database → nama: `revoshop_db`

**4. Jalankan migration**
```bash
export FLASK_APP=run.py
python3 -m flask db upgrade
```

**5. Jalankan Flask app**
```bash
python3 -m flask run
```

App berjalan di `http://127.0.0.1:5000`

## API Endpoints

### User
| Method | Endpoint | Deskripsi |
|---|---|---|
| POST | /users | Register user baru |
| POST | /auth/login | Login |
| GET | /users/\<id\> | Get user by ID |

### Products
| Method | Endpoint | Deskripsi |
|---|---|---|
| GET | /products | List semua produk |
| GET | /products/\<id\> | Get produk by ID |
| POST | /products | Buat produk baru |
| PUT | /products/\<id\> | Update produk |
| DELETE | /products/\<id\> | Hapus produk (diblok jika ada active order) |

### Categories
| Method | Endpoint | Deskripsi |
|---|---|---|
| GET | /categories | List semua kategori |
| GET | /categories/\<id\> | Get kategori by ID beserta produknya |
| POST | /categories | Buat kategori baru |
| PUT | /categories/\<id\> | Update kategori |
| DELETE | /categories/\<id\> | Hapus kategori |

### Orders
| Method | Endpoint | Deskripsi |
|---|---|---|
| GET | /orders?user_id=\<id\> | List semua order milik user |
| GET | /orders/\<id\> | Get order by ID beserta produknya |
| POST | /orders | Buat order baru |
| PUT | /orders/\<id\> | Update status order |
| DELETE | /orders/\<id\> | Hapus order |

## Menjalankan Tests

```bash
python3 -m pytest tests/ -v
```

## ERD

![ERD](ERD.png)
