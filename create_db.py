import sqlite3

connection = sqlite3.connect("lab.db")
cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS messages (
        id        INTEGER PRIMARY KEY AUTOINCREMENT,
        contact_id INTEGER,
        content   TEXT NOT NULL,
        timestamp TEXT NOT NULL,
        direction TEXT NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS contacts (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        name        TEXT NOT NULL,
        phone       TEXT,
        email       TEXT,
        notes       TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS calls (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        contact_id  INTEGER,
        timestamp   TEXT NOT NULL,
        duration_s  INTEGER,
        direction   TEXT NOT NULL,
        location    TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS locations (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp   TEXT NOT NULL,
        latitude    REAL NOT NULL,
        longitude   REAL NOT NULL,
        accuracy_m  REAL,
        source      TEXT
    )
''')

cursor.executemany('''
    INSERT INTO contacts (name, phone, email, notes)
    VALUES (?, ?, ?, ?)
''', [
    ("Greg Harmon",    "555-304-1782", "greg.harmon@email.com",  "College friend"),
    ("Sara Tillman",   "555-217-9934", "sara.t@webmail.net",     "Work contact"),
    ("Mike Delaney",   "555-408-5521", None,                     "Neighbor"),
    ("Priya Nath",     "555-619-2207", "priya.nath@inbox.com",   None),
    ("Carlos Mendez",  "555-713-8843", None,                     "Old roommate"),
])

cursor.executemany('''
    INSERT INTO messages (contact_id, content, timestamp, direction)
    VALUES (?, ?, ?, ?)
''', [
    (1, "Hey man whats up?",                   "2024-03-01 09:15:00", "incoming"),
    (1, "Not much, you free later?",            "2024-03-01 09:17:22", "outgoing"),
    (2, "Can you send me that report?",         "2024-03-02 14:03:45", "incoming"),
    (2, "Just emailed it over.",                "2024-03-02 14:11:10", "outgoing"),
    (3, "Heard a noise outside last night.",    "2024-03-03 22:45:00", "incoming"),
    (4, "Lunch tomorrow still on?",             "2024-03-04 11:30:05", "incoming"),
    (4, "Yes, noon works great.",               "2024-03-04 11:35:44", "outgoing"),
    (5, "Long time no talk!",                   "2024-03-05 18:22:31", "incoming"),
])

cursor.executemany('''
    INSERT INTO calls (contact_id, timestamp, duration_s, direction, location)
    VALUES (?, ?, ?, ?, ?)
''', [
    (1, "2024-03-01 10:00:00", 142,  "outgoing", "Miami, FL"),
    (2, "2024-03-02 15:30:00", 380,  "incoming", "Miami, FL"),
    (3, "2024-03-03 08:45:00", 60,   "incoming", "Miami, FL"),
    (4, "2024-03-04 12:15:00", 210,  "outgoing", "Orlando, FL"),
    (5, "2024-03-05 19:00:00", 495,  "incoming", "Orlando, FL"),
])

cursor.executemany('''
    INSERT INTO locations (timestamp, latitude, longitude, accuracy_m, source)
    VALUES (?, ?, ?, ?, ?)
''', [
    ("2024-03-01 09:00:00",  25.7617, -80.1918, 10.0, "GPS"),
    ("2024-03-02 14:00:00",  25.7741, -80.1977, 15.0, "GPS"),
    ("2024-03-03 22:40:00",  25.7617, -80.1918, 8.0,  "GPS"),
    ("2024-03-04 11:45:00",  28.5383, -81.3792, 20.0, "network"),
    ("2024-03-05 18:00:00",  28.5383, -81.3792, 12.0, "GPS"),
])

connection.commit()
connection.close()

print("Database created successfully.")