# Media Wrapped

A personal tracker for movies, shows, books and music I finish. It also generates a year-end "Wrapped" summary with stats like total hours, top genres and longest binge streak.

## Features

- Add items (movie, show, book, music) with creator, year and genres
- Log every time I finish something (date, duration, rating, notes)
- Rewatching or rereading is allowed, since an item can have many logs
- View all logs, newest first
- Generate a Wrapped for any year:
  - total things finished and total hours
  - hours by type
  - top genres
  - busiest month
  - highest rated item
  - favorite creator
  - longest binge streak

## Tech stack

- SQL Server (managed with SSMS)
- Python 3.14
- pyodbc with ODBC Driver 18 for SQL Server
- VS Code and Git

## Database design

Four tables:

| Table | Purpose |
|---|---|
| items | The movie, show, book or album itself |
| genres | List of genre names |
| item_genres | Links items and genres (many-to-many) |
| logs | Each time I finish an item |

One item can have many logs, and one item can have many genres. Rules are enforced with CHECK, FOREIGN KEY, UNIQUE and NOT NULL constraints.

## Project structure

```
media_wrapped/
├── app/
│   ├── main.py          # menu
│   ├── db.py            # database connection
│   ├── logs.py          # view, add item, log a finish
│   ├── stats.py         # Wrapped stats
│   └── test_connection.py
├── sql/
│   ├── schema.sql       # creates the tables
│   ├── seed.sql         # sample data
│   ├── queries.sql      # stats queries
│   └── test.sql         # checks and constraint tests
├── requirements.md
└── README.md
```

## How to run

1. Install SQL Server, SSMS, Python and the ODBC Driver 18 for SQL Server.
2. Create an empty database called `MediaTracker` in SSMS.
3. Run `sql/schema.sql`, then `sql/seed.sql` (once only) in SSMS.
4. Create a virtual environment and install the package:
   ```
   python -m venv venv
   venv\Scripts\Activate.ps1
   pip install pyodbc
   ```
5. If your server is not `localhost`, change it in `app/db.py`.
6. Start the app:
   ```
   python app/main.py
   ```

## Menu

```
1. View all logs
2. Add a new item
3. Log a finish
4. Generate Wrapped
5. Exit
```

## What I learned

- Designing a normalized database (3NF) with a many-to-many relationship
- Writing JOIN and GROUP BY queries, and the "gaps and islands" trick for streaks
- Connecting Python to SQL Server with pyodbc
- Using `?` placeholders to prevent SQL injection
- Validating input in Python while the database constraints act as a safety net

## Future work

- Edit and delete logs
- Search and filter
- Charts or a Streamlit web page
- Import history from CSV