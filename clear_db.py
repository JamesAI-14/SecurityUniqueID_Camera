import sqlite3

def clear_all():
    conn = sqlite3.connect("reid.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM detections")
    conn.commit()
    count = cursor.rowcount
    conn.close()
    if count == 0:
        print("No data found. Hence, nothing to delete.")
    else:
        print(f"Done! Deleted {count} records from the database.")

if __name__ == "__main__":
    confirm = input("Are you sure you want to delete ALL records? (yes/no): ")
    if confirm.lower() == "yes":
        clear_all()
    else:
        print("Cancelled. Nothing was deleted.")