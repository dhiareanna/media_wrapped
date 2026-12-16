from db import get_connection
def wrapped():
    year_text = input("Enter year: ").strip()
    if not year_text.isdigit():
        print("Year must be a number")
        return
    year = int(year_text)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) AS total_logs, SUM(duration_min) AS total_minutes FROM logs WHERE YEAR(date_finished) = ?", (year,))
    row = cursor.fetchone()
    if row.total_logs == 0:
        print("No logs found for", year)
        conn.close()
        return
    total_minutes = row.total_minutes
    if total_minutes is None:
        total_minutes = 0
    print("\n===== YOUR", year, "WRAPPED =====")
    print("You finished", row.total_logs, "things")
    print("Total time:", round(total_minutes / 60, 1), "hours")
    print("\nHours by type:")
    cursor.execute("SELECT items.item_type, SUM(logs.duration_min) AS minutes FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = ? GROUP BY items.item_type", (year,))
    for r in cursor.fetchall():
        minutes = r.minutes
        if minutes is None:
            minutes = 0
        print("  ", r.item_type, ":", round(minutes / 60, 1), "hours")
    print("\nTop genres:")
    cursor.execute("SELECT TOP 3 genres.genre_name, COUNT(*) AS times FROM logs JOIN item_genres ON logs.item_id = item_genres.item_id JOIN genres ON item_genres.genre_id = genres.genre_id WHERE YEAR(logs.date_finished) = ? GROUP BY genres.genre_name ORDER BY times DESC", (year,))
    for r in cursor.fetchall():
        print("  ", r.genre_name, ":", r.times)
    month_names = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    cursor.execute("SELECT TOP 1 MONTH(date_finished) AS month_number, COUNT(*) AS total FROM logs WHERE YEAR(date_finished) = ? GROUP BY MONTH(date_finished) ORDER BY total DESC", (year,))
    r = cursor.fetchone()
    print("\nBusiest month:", month_names[r.month_number], "with", r.total, "logs")
    cursor.execute("SELECT TOP 1 items.title, logs.rating FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = ? ORDER BY logs.rating DESC", (year,))
    r = cursor.fetchone()
    print("Highest rated:", r.title, "(" + str(r.rating) + "/10)")
    cursor.execute("SELECT TOP 1 items.creator, AVG(logs.rating * 1.0) AS avg_rating FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = ? GROUP BY items.creator HAVING COUNT(*) >= 2 ORDER BY avg_rating DESC", (year,))
    r = cursor.fetchone()
    if r is None:
        print("Favorite creator: not enough data")
    else:
        print("Favorite creator:", r.creator, "(average", round(float(r.avg_rating), 1) , ")")
    cursor.execute("SELECT TOP 1 MIN(d) AS streak_start, MAX(d) AS streak_end, COUNT(*) AS streak_days FROM (SELECT d, DATEADD(DAY, -ROW_NUMBER() OVER (ORDER BY d), d) AS grp FROM (SELECT DISTINCT date_finished AS d FROM logs WHERE YEAR(date_finished) = ?) AS days) AS numbered GROUP BY grp ORDER BY streak_days DESC", (year,))
    r = cursor.fetchone()
    print("Longest streak:", r.streak_days, "days (", r.streak_start, "to", r.streak_end, ")")
    print("=============================")
    conn.close()