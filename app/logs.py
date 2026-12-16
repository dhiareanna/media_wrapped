from db import get_connection
def view_logs():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT items.title, items.item_type, logs.date_finished, logs.rating FROM logs JOIN items ON logs.item_id = items.item_id ORDER BY logs.date_finished DESC")
    rows = cursor.fetchall()
    for row in rows:
        print(row.title, "|", row.item_type, "|", row.date_finished, "|", row.rating)
    conn.close()