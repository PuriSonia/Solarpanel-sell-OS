# SolarOS Tenant-Isolated Fullstack (Postgres + Alembic)

## Run locally
```bash
docker compose up --build
```

## Run migrations (first time + every deploy)
```bash
docker compose exec backend alembic -c alembic.ini upgrade head
```

## URLs
- Frontend: http://localhost:3000
- Backend docs: http://localhost:8000/docs
- Health: http://localhost:8000/health
