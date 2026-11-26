import sqlite3

def safe_transfer_operation(db_path: str, book_id: int, reader_id: int):
    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE books SET is_available = 0 WHERE id = ? AND is_available = 1", (book_id,))
            if cursor.rowcount == 0:
                raise ValueError("Книга недоступна для видачі!")
            cursor.execute("INSERT INTO loans (book_id, reader_id) VALUES (?, ?)", (book_id, reader_id))
            conn.commit()
    except Exception as e:
        print(f"Помилка транзакції: {e}")