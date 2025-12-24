Quick setup: MySQL with Docker

1) Start MySQL using Docker Compose (from the project root):

```bash
docker compose up -d
```

This creates a `mysql` service exposing port `3306` and runs `mysql-init/init_db.sql` to create the database, tables, and a test user (`test@example.com` / `test`).

2) Export environment variables so `app.py` picks them up (PowerShell example):

```powershell
setx MYSQL_HOST "localhost"
setx MYSQL_USER "appuser"
setx MYSQL_PASS "apppass"
setx MYSQL_DB   "food_freshness_db"
```

Then open a new terminal and start the Flask app:

```bash
python app.py
```

3) Test endpoints:

- Ping:
```bash
curl.exe -v http://127.0.0.1:5000/ping
```

- Login (PowerShell):
```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:5000/login' -Method Post -Headers @{ 'Content-Type'='application/json' } -Body (ConvertTo-Json @{ email='test@example.com'; password='test' }) -UseBasicParsing
```

Notes:
- Passwords are stored in plaintext in this example for simplicity — use hashed passwords in real deployments.
- If you prefer different credentials, update `docker-compose.yml` environment variables and the `mysql-init/init_db.sql` accordingly.
