USE MediaTracker;
CREATE TABLE items (
    item_id INT IDENTITY(1,1) PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    item_type VARCHAR(10) NOT NULL,
    creator VARCHAR(50),
    release_year INT,
    CHECK (item_type IN ('movie', 'show', 'book', 'music'))
);
CREATE TABLE genres (
    genre_id INT IDENTITY(1,1) PRIMARY KEY,
    genre_name VARCHAR(30) NOT NULL UNIQUE
);
CREATE TABLE item_genres (
    item_id INT NOT NULL,
    genre_id INT NOT NULL,
    PRIMARY KEY (item_id, genre_id),
    FOREIGN KEY (item_id) REFERENCES items(item_id),
    FOREIGN KEY (genre_id) REFERENCES genres(genre_id)
);
CREATE TABLE logs (
    log_id INT IDENTITY(1,1) PRIMARY KEY,
    item_id INT NOT NULL,
    date_finished DATE NOT NULL,
    duration_min INT,
    rating INT,
    notes VARCHAR(200),
    FOREIGN KEY (item_id) REFERENCES items(item_id),
    CHECK (rating BETWEEN 1 AND 10)
);