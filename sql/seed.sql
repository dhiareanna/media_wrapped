USE MediaTracker;
INSERT INTO items (title, item_type, creator, release_year) VALUES ('Inception', 'movie', 'Christopher Nolan', 2010);
INSERT INTO items (title, item_type, creator, release_year) VALUES ('Dark', 'show', 'Baran bo Odar', 2017);
INSERT INTO items (title, item_type, creator, release_year) VALUES ('Atomic Habits', 'book', 'James Clear', 2018);
INSERT INTO items (title, item_type, creator, release_year) VALUES ('Interstellar', 'movie', 'Christopher Nolan', 2014);

INSERT INTO genres (genre_name) VALUES ('Sci-Fi');
INSERT INTO genres (genre_name) VALUES ('Thriller');
INSERT INTO genres (genre_name) VALUES ('Self-help');

INSERT INTO item_genres VALUES (1, 1);
INSERT INTO item_genres VALUES (1, 2);
INSERT INTO item_genres VALUES (2, 1);
INSERT INTO item_genres VALUES (2, 2);
INSERT INTO item_genres VALUES (3, 3);
INSERT INTO item_genres VALUES (4, 1);

INSERT INTO logs (item_id, date_finished, duration_min, rating, notes) VALUES (1, '2026-01-10', 148, 9, 'mind bending');
INSERT INTO logs (item_id, date_finished, duration_min, rating, notes) VALUES (1, '2026-03-05', 148, 9, 'watched again');
INSERT INTO logs (item_id, date_finished, duration_min, rating, notes) VALUES (2, '2026-02-01', 500, 10, 'amazing show');
INSERT INTO logs (item_id, date_finished, duration_min, rating, notes) VALUES (3, '2026-02-02', 360, 8, 'very useful');
INSERT INTO logs (item_id, date_finished, duration_min, rating, notes) VALUES (4, '2026-02-03', 169, 9, 'loved it');
