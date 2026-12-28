import json
import requests
from pathlib import Path
import sqlite3   # built into Python, nothing to install


# ---------- Paths ----------
HERE = Path(__file__).parent        # the Project folder
OUT = HERE / "Output"               # every result lands here
OUT.mkdir(exist_ok=True)            # make Output if it isn't there yet


# ---------- Config ----------
# companies.json holds the list of Lever company slugs, e.g. {"lever": ["palantir", "paytm", ...]}
with open(HERE / "companies.json", "r") as f:   # f is the file handle, not the filename
    config = json.load(f)
lever = config["lever"]


# ---------- Fetch + normalise ----------
# postings is a LIST (square brackets) that collects every job across every company.
# It sits ABOVE both loops so it never gets reset.
# Each item inside it is a DICT (curly braces): one job.
# Names: postings (with s) = the whole list, posting (no s) = one job.
postings = []

for company_name in lever:
    url = f"https://api.lever.co/v0/postings/{company_name}?mode=json"
    r = requests.get(url)
    data = r.json()                 # () matters: r.json is the method, r.json() is the data

    # Skip check: a real Lever board returns a list of jobs.
    # A bad slug (like Netflix) returns a dict like {"ok": false, ...}, so skip it.
    if not isinstance(data, list):
        print(f"Skipping {company_name}: {data}")
        continue

    print(company_name, len(data))
    # Raw dump per company, so we can always look at what Lever actually sent.
    with open(OUT / f"{company_name}.json", "w") as f:
        json.dump(data, f, indent=2)

    for job in data:
        # Our Posting schema: keep only the 6 fields we care about.
        # Left side = OUR key name. Right side = LEVER's field name.
        #   title    <- "text"
        #   url      <- "hostedUrl" (the job page; applyUrl is the same link + /apply, so we skip it)
        #   company  <- not from Lever at all, it's our loop variable
        # .get() returns None instead of crashing if a field is missing.
        posting = {'id': job.get('id'),
                   'title': job.get('text'),
                   # location is two levels deep: job -> categories -> location.
                   # Dot doesn't work on dict keys, so it's two .get() calls.
                   # FIX: {} fallback, because if categories is missing, .get() on None crashes.
                   'location': job.get('categories', {}).get('location'),
                   'url': job.get('hostedUrl'),
                   'createdAt': job.get('createdAt'),   # big millisecond number
                   'company': company_name}
        postings.append(posting)    # inside the inner loop, so every job lands in the list


# ---------- JSON dump (today's snapshot) ----------
# Outside BOTH loops (left edge): write the file once, with every posting in it.
# Inside a loop it would overwrite the file once per job.
# Note: this file is rewritten every run, so it only ever knows "today".
with open(OUT / "postings.json", "w") as f:
    json.dump(postings, f, indent=2)
print(len(postings))                # should be Palantir + Paytm, e.g. 315 + 187 = 502


# ---------- SQLite (memory between runs + dedupe) ----------
# Why SQLite: the JSON forgets everything each run. The database file keeps every
# job between runs, so later we can ask "what's new since last week?"
# It's a real database engine running INSIDE this script as a library:
# no server, no port, no login. The whole database is the one file jobs.db.
# Not temporary, not a backup: the file IS the database, and it stays on disk.
# connect() creates jobs.db on the first run, then just opens it after that.
# Open it once, never inside a loop.
conn = sqlite3.connect(OUT / "jobs.db")

# The filing cabinet. id is the PRIMARY KEY: each id can appear only once,
# so the cabinet refuses a duplicate case number.
# (Same idea as the coat check: the database checks and writes in one move,
# so two copies of the same job can't both get in.)
# IF NOT EXISTS: a second run won't crash because the table's already there.
# createdAt is INTEGER (not TEXT) so it sorts properly as a number.
# Commas go BETWEEN columns; inside one column it's just spaces: id TEXT PRIMARY KEY.
# FIX: was "localtion".
conn.execute('''CREATE TABLE IF NOT EXISTS postings (
    id TEXT PRIMARY KEY,
    title TEXT,
    location TEXT,
    url TEXT,
    createdAt INTEGER,
    company TEXT
)''')

for posting in postings:            # posting = one job dict on each pass
    # The string is a form with blanks. :id, :title... are named blanks.
    # The posting dict is the filled-in answers. execute matches each blank's name
    # to a key in the dict, so the names must match the dict keys exactly
    # (:title, not :text; :createdAt, capital A, because that's our dict key).
    # INSERT OR IGNORE: if this id is already in the cabinet, skip it quietly.
    # This is an upsert cousin: "insert, and if the key's taken, do nothing".
    conn.execute('INSERT OR IGNORE INTO postings VALUES (:id, :title, :location, :url, :createdAt, :company)', posting)

# FIX: moved out of the loop. Until commit, inserts are only a draft;
# commit says "okay, make it real". No message inside, this isn't git.
# Once at the end is enough (and much faster than 502 commits).
conn.commit()

# Ask the table how many rows it holds. fetchone() hands back one row as a tuple,
# which is why it prints like (502,).
# Dedupe test: run the script twice. Still 502 (not 1004) means the key did its job.
print(conn.execute("SELECT COUNT(*) FROM postings").fetchone())

conn.close()                        # tidy up the connection when we're done