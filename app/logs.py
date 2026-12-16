from datetime import datetime
from db import get_connection
def view_logs():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT items.title, items.item_type, logs.date_finished, logs.rating FROM logs JOIN items ON logs.item_id = items.item_id ORDER BY logs.date_finished DESC")
    rows = cursor.fetchall()
    for row in rows:
        print(row.title, "|", row.item_type, "|", row.date_finished, "|", row.rating)
    conn.close()
def view_items():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT item_id, title, item_type FROM items ORDER BY item_id")
    rows = cursor.fetchall()
    for row in rows:
        print(row.item_id, "|", row.title, "|", row.item_type)
    conn.close()
def add_item():
    title = input("Title: ").strip()
    if title == "":
        print("Title cannot be empty")
        return
    item_type = input("Type (movie/show/book/music): ").strip().lower()
    if item_type not in ["movie", "show", "book", "music"]:
        print("Invalid type")
        return
    creator = input("Creator (director/author/artist): ").strip()
    year_text = input("Release year: ").strip()
    if not year_text.isdigit():
        print("Year must be a number")
        return
    release_year = int(year_text)
    genre_text = input("Genres (separate with commas): ")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT item_id FROM items WHERE title = ? AND item_type = ?", (title, item_type))
    if cursor.fetchone() is not None:
        print("This item already exists")
        conn.close()
        return
    cursor.execute("INSERT INTO items (title, item_type, creator, release_year) VALUES (?, ?, ?, ?)", (title, item_type, creator, release_year))
    conn.commit()
    cursor.execute("SELECT item_id FROM items WHERE title = ? AND item_type = ?", (title, item_type))
    item_id = cursor.fetchone().item_id
    for g in genre_text.split(","):
        genre_name = g.strip()
        if genre_name == "":
            continue
        cursor.execute("SELECT genre_id FROM genres WHERE genre_name = ?", (genre_name,))
        row = cursor.fetchone()
        if row is None:
            cursor.execute("INSERT INTO genres (genre_name) VALUES (?)", (genre_name,))
            conn.commit()
            cursor.execute("SELECT genre_id FROM genres WHERE genre_name = ?", (genre_name,))
            row = cursor.fetchone()
        genre_id = row.genre_id
        cursor.execute("INSERT INTO item_genres (item_id, genre_id) VALUES (?, ?)", (item_id, genre_id))
        conn.commit()
    print("Item added")
    conn.close()
def add_log():
    view_items()
    id_text = input("Enter item id: ").strip()
    if not id_text.isdigit():
        print("Item id must be a number")
        return
    item_id = int(id_text)
    date_text = input("Date finished (YYYY-MM-DD): ").strip()
    try:
        date_finished = datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Wrong date format")
        return
    if date_finished > datetime.now():
        print("Date cannot be in the future")
        return
    duration_text = input("Duration in minutes: ").strip()
    if not duration_text.isdigit():
        print("Duration must be a number")
        return
    duration = int(duration_text)
    rating_text = input("Rating (1-10): ").strip()
    if not rating_text.isdigit():
        print("Rating must be a number")
        return
    rating = int(rating_text)
    if rating < 1 or rating > 10:
        print("Rating must be between 1 and 10")
        return
    notes = input("Notes: ").strip()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT item_id FROM items WHERE item_id = ?", (item_id,))
    if cursor.fetchone() is None:
        print("No item with that id")
        conn.close()
        return
    cursor.execute("INSERT INTO logs (item_id, date_finished, duration_min, rating, notes) VALUES (?, ?, ?, ?, ?)", (item_id, date_text, duration, rating, notes))
    conn.commit()
    print("Log added")
    conn.close()