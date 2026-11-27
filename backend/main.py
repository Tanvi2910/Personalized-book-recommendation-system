from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db_config import create_connection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def run_query(query, params=()):
    connection = create_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(query, params)
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows


@app.get("/")
def home():
    return {"message": "Book Recommender API is running"}


@app.get("/users")
def get_users():
    return run_query("SELECT user_id, name FROM users")


@app.get("/books")
def get_books():
    return run_query("SELECT * FROM books")


@app.get("/recommend/{user_id}")
def recommend(user_id: int):
    query = """
    SELECT b.book_id, b.title, b.genre,
           COUNT(*) AS score,
           ROUND(AVG(rh.rating), 1) AS avg_rating
    FROM reading_history rh
    JOIN books b ON b.book_id = rh.book_id
    WHERE rh.user_id IN (
        SELECT DISTINCT rh2.user_id
        FROM reading_history rh2
        WHERE rh2.user_id <> %s
          AND rh2.book_id IN (
              SELECT book_id FROM reading_history
              WHERE user_id = %s AND rating >= 4
          )
    )
    AND rh.rating >= 4
    AND rh.book_id NOT IN (
        SELECT book_id FROM reading_history WHERE user_id = %s
    )
    GROUP BY b.book_id, b.title, b.genre
    ORDER BY score DESC, avg_rating DESC, b.book_id
    LIMIT 5
    """
    return run_query(query, (user_id, user_id, user_id))