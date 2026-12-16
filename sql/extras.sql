USE MediaTracker;
GO

DROP VIEW IF EXISTS vw_log_details;
GO
DROP INDEX IF EXISTS idx_logs_date ON logs;
GO
DROP PROCEDURE IF EXISTS usp_YearSummary;
GO
DROP PROCEDURE IF EXISTS usp_TopGenres;
GO

CREATE VIEW vw_log_details AS
SELECT logs.log_id, items.title, items.item_type, items.creator, logs.date_finished, logs.duration_min, logs.rating, logs.notes
FROM logs
JOIN items ON logs.item_id = items.item_id;
GO

CREATE INDEX idx_logs_date ON logs(date_finished);
GO

CREATE PROCEDURE usp_YearSummary @year INT
AS
BEGIN
    SELECT COUNT(*) AS total_logs, SUM(duration_min) AS total_minutes, SUM(duration_min) / 60.0 AS total_hours
    FROM logs
    WHERE YEAR(date_finished) = @year;
END
GO

CREATE PROCEDURE usp_TopGenres @year INT
AS
BEGIN
    SELECT TOP 3 genres.genre_name, COUNT(*) AS times
    FROM logs
    JOIN item_genres ON logs.item_id = item_genres.item_id
    JOIN genres ON item_genres.genre_id = genres.genre_id
    WHERE YEAR(logs.date_finished) = @year
    GROUP BY genres.genre_name
    ORDER BY times DESC;
END
GO
DROP TRIGGER IF EXISTS trg_no_future_logs;
GO

CREATE TRIGGER trg_no_future_logs
ON logs
AFTER INSERT, UPDATE
AS
BEGIN
    IF EXISTS (SELECT 1 FROM inserted WHERE date_finished > CAST(GETDATE() AS DATE))
    BEGIN
        ROLLBACK TRANSACTION;
        RAISERROR('Finish date cannot be in the future', 16, 1);
    END
END
GO