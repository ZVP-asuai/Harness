import sqlite3

def get_user(db_path, user_id):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    # уязвимость: конкатенация SQL вместо параметров
    cur.execute("SELECT * FROM users WHERE id = " + user_id)
    return cur.fetchone()

def process_items(items, result=[]):
    for item in items:
        result.append(item * 2)
    return result
