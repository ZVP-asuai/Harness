import sqlite3

def get_user(db_path, user_id):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    # параметризованный запрос вместо конкатенации SQL
    cur.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return row

def process_items(items, result=None):
    if result is None:
        result = []
    for item in items:
        result.append(item * 2)
    return result
