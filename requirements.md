# Requirements: Media Wrapped

## 1. Project summary
A personal app to log movies, shows, books, and music I finish, then
generate a year-end "Wrapped" summary of my stats.

## 2. Functional requirements

| ID  | Requirement                                              | Priority     |
|-----|----------------------------------------------------------|--------------|
| F1  | Add a new item (title, type, creator, release year)      | Must         |
| F2  | Assign one or more genres to an item                     | Must         |
| F3  | Log a finish (date, duration, rating, notes)             | Must         |
| F4  | Allow the same item to be logged more than once          | Must         |
| F5  | List all logs, newest first                              | Must         |
| F6  | Wrapped: total items and total hours for a chosen year   | Must         |
| F7  | Wrapped: top genres                                      | Must         |
| F8  | Wrapped: hours split by type                             | Must         |
| F9  | Choose which year to generate the Wrapped for            | Must         |
| F10 | Edit or delete a log entry                               | Should       |
| F11 | Filter logs by year and by type                          | Should       |
| F12 | Search an item by title                                  | Should       |
| F13 | Wrapped: busiest month                                   | Should       |
| F14 | Wrapped: highest rated items and favorite creator        | Should       |
| F15 | Wrapped: longest binge streak                            | Should       |
| F16 | Show Wrapped as summary "cards" (headline + fun line)    | Should       |
| F17 | Charts (genres, monthly activity)                        | Nice to have |
| F18 | Import past history from a CSV file                      | Nice to have |
| F19 | Auto-fetch metadata from an API                          | Nice to have |
| F20 | Export Wrapped as an image or HTML page                  | Nice to have |

## 3. Non-functional requirements

| ID  | Requirement                                                   | Priority     |
|-----|---------------------------------------------------------------|--------------|
| N1  | Rating must be between 1 and 10                               | Must         |
| N2  | Title cannot be empty                                         | Must         |
| N3  | Item type limited to movie, show, book, music                 | Must         |
| N4  | No duplicate items (same title and type)                      | Should       |
| N5  | Finish date cannot be in the future                           | Should       |
| N6  | Bad input shows a clear message instead of crashing           | Should       |
| N7  | Yearly stats return instantly on a few thousand rows          | Should       |
| N8  | SQL kept in .sql files, code split into small functions       | Should       |
| N9  | README explains setup and usage                               | Should       |
| N10 | No passwords or secrets committed to Git                      | Must         |

## 4. Duration decision

- Movies and shows: runtime in minutes
- Books: pages 2 minutes per page (decide the number, e.g. 2)
- Music: album or track length in minutes

## 5. Out of scope (for now)

- Multiple users or login
- Mobile app
- Recommendations
- Online deployment

## 6. Version plan

- **v1:** all Musts, using a terminal menu
- **v2:** all Shoulds
- **v3:** Nice to haves, such as Streamlit UI and charts