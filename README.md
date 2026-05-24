The calorie multipliers come from standard nutritional science:
- **Protein:** 4 kcal per gram
- **Carbohydrates:** 4 kcal per gram
- **Fat:** 9 kcal per gram

The deficit is **only accepted if it is between 100 and 200 kcal**. This enforces a safe and moderate calorie deficit for healthy weight loss. A deficit lower than 100 kcal is negligible, and a deficit greater than 200 kcal may be too aggressive depending on the user's goals.

---

## Database

- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Table name:** `Fitness_Track`
- **Columns:** `date` (PK, String), `defi` (Integer)

The table is created automatically on app startup via:
```python
Base.metadata.create_all(bind=engine)
```

---

## CORS

Cross-Origin Resource Sharing is enabled to allow the frontend (served from a local HTML file or a different origin) to communicate with the API.

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
)
```

> In production, replace `allow_origins=["*"]` with your specific frontend domain for security.

---

## Frontend

The frontend (`index.html`) is a single-file HTML/CSS/JavaScript application.

> 🤖 Frontend Prototyping: The UI is a Vanilla SPA generated using Anthropic's Claude. This allowed for rapid iteration of the visual layer, live validation, and API integration, keeping the engineering focus entirely on the backend FastAPI logic and database architecture..

**Features:**
- Live calorie deficit preview as you type, color-coded (green = valid, orange = too high, red = too low)
- Date picker defaulting to today
- POST to `/intake` with full error display
- History tab that fetches and displays all records from `/History` in a table

---

## Setup & Running

### 1. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary
```

### 2. Configure the database

Edit `database.py` and update the connection string with your PostgreSQL credentials:

```python
db_url = "postgresql://your_user:your_password@localhost:your_port/your_db"
```

### 3. Run the server

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

### 4. Open the frontend

Open `index.html` in your browser. Make sure the API URL in the frontend matches where your server is running.

### 5. API Docs

FastAPI auto-generates interactive documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
## Technical Debt & Future Roadmap