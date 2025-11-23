
def fetch_view_rows(view_name: str):
    """
    Fetch all rows from a given view and return
    (rows, column_names).
    """
    cur.execute(f"SELECT * FROM {view_name};")
    rows = cur.fetchall()
    cols = [d[0] for d in cur.description]
    return rows, cols
