import sqlite3

conn = sqlite3.connect('face_recognition.db')
cursor = conn.cursor()

# # Xóa dữ liệu với id = 8
# cursor.execute("DELETE FROM faces WHERE id = ?", (5,))
# conn.commit()

cursor.execute("SELECT * FROM faces")
rows = cursor.fetchall()

# Hiển thị dữ liệu
print("ID | Name")
for row in rows:
    print(f"{row[0]} | {row[1]}")

conn.close()

