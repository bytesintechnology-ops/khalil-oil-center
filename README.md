# Khalil Oil Center — Smart Vehicle Lubricant Finder

A web application for automotive oil shop owners. Enter a VIN, decode the vehicle, pick a component, and get the exact lubricant specification with compatible product recommendations.

## Quick Start

```bash
# 1. Start all services
docker compose up --build

# 2. Create database tables
docker compose exec backend python bootstrap.py

# 3. Load seed data
docker compose exec backend psql postgresql://khalil:khalil@postgres:5432/khalil_oil -f /app/../database/seed.sql
# Or copy the file first:
# docker cp database/seed.sql khalil-oil-center-backend-1:/app/seed.sql
# docker compose exec backend psql $DATABASE_URL -f /app/seed.sql

# 4. Run tests
docker compose exec backend pytest -v

# 5. Open the app
# http://localhost:5173
```

## Features

- VIN decoding via NHTSA vPIC (free, no API key required)
- 8 pre-seeded vehicle configurations (Toyota, Honda, Hyundai, Kia, Mercedes, BMW, VW, Nissan)
- 25+ verified lubricant products with OEM approval tracking
- Recommendation engine: OFFICIALLY APPROVED vs SPECIFICATION MATCH
- English / Arabic with full RTL support
- Admin panel for data corrections (JWT protected)

## No Prices

This application intentionally contains no pricing data, inventory management, or sales functionality.

## Stack

- **Frontend**: React 18 + TypeScript + Vite + Tailwind CSS + i18next
- **Backend**: Python 3.12 + FastAPI + SQLAlchemy 2.0 async + PostgreSQL 16
- **Auth**: JWT (python-jose + passlib bcrypt)
- **Infra**: Docker + docker-compose

## Default Admin

- Email: `admin@khalil-oil.local`
- Password: `admin123`

Change the password after first login via the admin corrections API.

## API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/vin/decode` | Decode VIN → vehicle profile + components |
| GET | `/api/recommendations/{config_id}/{component_code}` | Get lubricant recommendations |
| POST | `/api/admin/corrections` | Apply data correction (admin JWT required) |
| POST | `/api/auth/token` | Login (OAuth2 password grant) |
| GET | `/api/health` | Health check |
