import pymysql

try:
    conn = pymysql.connect(
        host="localhost", user="root", password="root",
        charset="utf8", connect_timeout=10
    )
    cursor = conn.cursor()

    cursor.execute("SELECT VERSION()")
    version = cursor.fetchone()
    print(f"MySQL version: {version[0]}")

    cursor.execute("SHOW DATABASES LIKE 'ai_exam_system'")
    db_exists = cursor.fetchone()
    if db_exists:
        print("Database 'ai_exam_system' already EXISTS.")
    else:
        print("Database 'ai_exam_system' not found — creating...")
        cursor.execute(
            "CREATE DATABASE IF NOT EXISTS ai_exam_system "
            "DEFAULT CHARACTER SET utf8 COLLATE utf8_unicode_ci"
        )
        conn.commit()
        print("Database created successfully!")

    conn.close()
    print("MySQL connection OK.")

except Exception as e:
    print(f"ERROR: {e}")
