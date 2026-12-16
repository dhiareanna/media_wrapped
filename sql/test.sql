USE MediaTracker;
SELECT * FROM items;
SELECT * FROM genres;
SELECT * FROM item_genres;
SELECT * FROM logs;

SELECT items.title, items.item_type, logs.date_finished, logs.rating
FROM logs
JOIN items ON logs.item_id = items.item_id;

SELECT items.title, genres.genre_name
FROM items
JOIN item_genres ON items.item_id = item_genres.item_id
JOIN genres ON item_genres.genre_id = genres.genre_id;

INSERT INTO items (title, item_type) VALUES ('Test', 'podcast');
INSERT INTO logs (item_id, date_finished, rating) VALUES (1, '2026-01-01', 15);
INSERT INTO logs (item_id, date_finished, rating) VALUES (999, '2026-01-01', 8);

SELECT COUNT(*) FROM logs;