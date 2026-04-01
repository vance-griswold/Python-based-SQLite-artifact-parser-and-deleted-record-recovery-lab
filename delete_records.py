import sqlite3

conn = sqlite3.connect("lab.db")
cursor = conn.cursor()

# Delete a couple of messages and a contact
cursor.execute("DELETE FROM messages WHERE id IN (2, 1)")
cursor.execute("DELETE FROM contacts WHERE id = 2")

conn.commit()

# Force WAL checkpoint so deletions flush to the main .db file
cursor.execute("PRAGMA wal_checkpoint(TRUNCATE)")

conn.close()
print("Records deleted and WAL checkpointed.")