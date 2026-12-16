from db import get_connection
def wrapped():
    year = input("Enter year: ")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*), SUM(duration_min) FROM logs WHERE YEAR(date_finished) = ?", (year,))
    row = cursor.fetchone()
    if row[0] == 0:
        print("No logs found for", year)
        conn.close()
        return
    print("\n===== YOUR", year, "WRAPPED =====")
    print("Total things finished:", row[0])
    print("Total hours:", round(row[1] / 60, 1))
    print("\nHours by type:")
    cursor.execute("SELECT items.item_type, SUM(logs.duration_min) FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = ? GROUP BY items.item_type", (year,))
    for row in cursor.fetchall():
        print(row[0], ":", round(row[1] / 60, 1))
    print("\nTop genres:")
    cursor.execute("SELECT TOP 3 genres.genre_name, COUNT(*) FROM logs JOIN item_genres ON logs.item_id = item_genres.item_id JOIN genres ON item_genres.genre_id = genres.genre_id WHERE YEAR(logs.date_finished) = ? GROUP BY genres.genre_name ORDER BY COUNT(*) DESC", (year,))
    for row in cursor.fetchall():
        print(row[0], ":", row[1])
    cursor.execute("SELECT TOP 1 MONTH(date_finished), COUNT(*) FROM logs WHERE YEAR(date_finished) = ? GROUP BY MONTH(date_finished) ORDER BY COUNT(*) DESC", (year,))
    row = cursor.fetchone()
    print("\nBusiest month (number):", row[0], "with", row[1], "logs")
    cursor.execute("SELECT TOP 1 items.title, logs.rating FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = ? ORDER BY logs.rating DESC", (year,))
    row = cursor.fetchone()
    print("Highest rated:", row[0], "-", row[1], "/ 10")
    cursor.execute("SELECT TOP 1 items.creator, AVG(logs.rating * 1.0) FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = ? GROUP BY items.creator HAVING COUNT(*) >= 2 ORDER BY AVG(logs.rating * 1.0) DESC", (year,))
    row = cursor.fetchone()
    if row is None:
        print("Favorite creator: not enough data")
    else:
        print("Favorite creator:", row[0], "- average", round(float(row[1]), 1))
    cursor.execute("SELECT TOP 1 MIN(d), MAX(d), COUNT(*) FROM (SELECT d, DATEADD(DAY, -ROW_NUMBER() OVER (ORDER BY d), d) AS grp FROM (SELECT DISTINCT date_finished AS d FROM logs WHERE YEAR(date_finished) = ?) AS days) AS numbered GROUP BY grp ORDER BY COUNT(*) DESC", (year,))
    row = cursor.fetchone()
    print("Longest streak:", row[2], "days (", row[0], "to", row[1], ")")
    conn.close()