from db import get_connection
def show_logs_with_id():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT logs.log_id, items.title, logs.date_finished, logs.rating, logs.notes FROM logs JOIN items ON logs.item_id = items.item_id ORDER BY logs.log_id")
    rows = cursor.fetchall()
    for row in rows:
        print(row.log_id, "|", row.title, "|", row.date_finished, "|", row.rating, "|", row.notes)
    conn.close()
def delete_log():
    show_logs_with_id()
    id_text = input("Enter log id to delete: ").strip()
    if not id_text.isdigit():
        print("Log id must be a number")
        return
    log_id = int(id_text)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT log_id FROM logs WHERE log_id = ?", (log_id,))
    if cursor.fetchone() is None:
        print("No log with that id")
        conn.close()
        return
    confirm = input("Are you sure? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled")
        conn.close()
        return
    cursor.execute("DELETE FROM logs WHERE log_id = ?", (log_id,))
    conn.commit()
    print("Log deleted")
    conn.close()
def edit_log():
    show_logs_with_id()
    id_text = input("Enter log id to edit: ").strip()
    if not id_text.isdigit():
        print("Log id must be a number")
        return
    log_id = int(id_text)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT rating, notes FROM logs WHERE log_id = ?", (log_id,))
    row = cursor.fetchone()
    if row is None:
        print("No log with that id")
        conn.close()
        return
    rating = row.rating
    notes = row.notes
    new_rating = input("New rating 1-10 (press Enter to keep " + str(rating) + "): ").strip()
    if new_rating != "":
        if not new_rating.isdigit():
            print("Rating must be a number")
            conn.close()
            return
        if int(new_rating) < 1 or int(new_rating) > 10:
            print("Rating must be between 1 and 10")
            conn.close()
            return
        rating = int(new_rating)
    new_notes = input("New notes (press Enter to keep): ").strip()
    if new_notes != "":
        notes = new_notes
    cursor.execute("UPDATE logs SET rating = ?, notes = ? WHERE log_id = ?", (rating, notes, log_id))
    conn.commit()
    print("Log updated")
    conn.close()