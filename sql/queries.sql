USE MediaTracker;
SELECT COUNT(*) AS total_logs, SUM(duration_min) AS total_minutes, SUM(duration_min) / 60.0 AS total_hours FROM logs WHERE YEAR(date_finished) = 2026;

SELECT items.item_type, SUM(logs.duration_min) / 60.0 AS hours FROM logs JOIN items ON logs.item_id = items.item_id WHERE YEAR(logs.date_finished) = 2026 GROUP BY items.item_type;

SELECT genres.genre_name, COUNT(*) AS times FROM logs JOIN item_genres ON logs.item_id = item_genres.item_id JOIN genres ON item_genres.genre_id = genres.genre_id WHERE YEAR(logs.date_finished) = 2026 GROUP BY genres.genre_name ORDER BY times DESC;

SELECT MONTH(date_finished) AS month_number, COUNT(*) AS total FROM logs WHERE YEAR(date_finished) = 2026 GROUP BY MONTH(date_finished) ORDER BY total DESC;

SELECT TOP 1 items.title, logs.rating FROM logs JOIN items ON logs.item_id = items.item_id ORDER BY logs.rating DESC;