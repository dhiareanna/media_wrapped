from db import get_connection
def search_item():
    word = input("Enter part of the title: ").strip()
    if word == "":
        print("Please type something")
        return
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT item_id, title, item_type, creator, release_year FROM items WHERE title LIKE ?", ("%" + word + "%",))
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No items found")
    else:
        for row in rows:
            print(row.item_id, "|", row.title, "|", row.item_type, "|", row.creator, "|", row.release_year)
    conn.close()
def filter_logs():
    year = input("Year (press Enter for all years): ").strip()
    item_type = input("Type - movie/show/book/music (press Enter for all): ").strip().lower()
    if year != "" and not year.isdigit():
        print("Year must be a number")
        return
    if item_type != "" and item_type not in ["movie", "show", "book", "music"]:
        print("Invalid type")
        return
    query = "SELECT items.title, items.item_type, logs.date_finished, logs.rating FROM logs JOIN items ON logs.item_id = items.item_id WHERE 1 = 1"
    values = []
    if year != "":
        query = query + " AND YEAR(logs.date_finished) = ?"
        values.append(int(year))
    if item_type != "":
        query = query + " AND items.item_type = ?"
        values.append(item_type)
    query = query + " ORDER BY logs.date_finished DESC"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, values)
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No logs found")
    else:
        for row in rows:
            print(row.title, "|", row.item_type, "|", row.date_finished, "|", row.rating)
    conn.close()