import sqlite3
import re
import sys

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect('emaildb.sqlite')
cur = conn.cursor()

# Create the table if it doesn't exist, or clear existing data
cur.execute('DROP TABLE IF EXISTS Counts')
cur.execute('CREATE TABLE Counts (org TEXT, count INTEGER)')

# Open and read the mbox.txt file
fname = 'mbox.txt'
if len(sys.argv) > 1:
    fname = sys.argv[1]

try:
    fh = open(fname)
except:
    print('File cannot be opened:', fname)
    exit()

# Process each line in the file
for line in fh:
    # Look for lines that start with "From: "
    if not line.startswith('From: '):
        continue

    # Extract email address using regex
    # The format is typically "From: Name <email@domain.com>" or "From: email@domain.com"
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', line)

    if email_match:
        email = email_match.group()
        # Extract domain (organization) from email
        org = email.split('@')[1]

        # Check if organization already exists in database
        cur.execute('SELECT count FROM Counts WHERE org = ?', (org,))
        row = cur.fetchone()

        if row is None:
            # Insert new organization
            cur.execute('INSERT INTO Counts (org, count) VALUES (?, 1)', (org,))
        else:
            # Update existing organization count
            cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?', (org,))

# Commit all changes at once (for better performance)
conn.commit()

# Display results sorted by count (descending)
print('Top 10 organizations by email count:')
cur.execute('SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10')
for row in cur.fetchall():
    print(f'{row[1]:3d} {row[0]}')

# Get total number of organizations
cur.execute('SELECT COUNT(*) FROM Counts')
total_orgs = cur.fetchone()[0]
print(f'\nTotal organizations: {total_orgs}')

# Get the top organization count
cur.execute('SELECT MAX(count) FROM Counts')
top_count = cur.fetchone()[0]
print(f'Top organization count: {top_count}')

# Close the database connection
cur.close()
conn.close()

print('\nDatabase saved as emaildb.sqlite')