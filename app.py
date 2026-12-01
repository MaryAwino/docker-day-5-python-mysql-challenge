import os
from flask import Flask
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "database")
DB_USER = os.environ.get("DB_USER", "mary")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("DB_NAME", "day5_db")


def get_database_data():
    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS challenge_data (
                id INT PRIMARY KEY,
                topic VARCHAR(100),
                message VARCHAR(255)
            )
        """)

        cursor.execute("""
            INSERT INTO challenge_data (id, topic, message)
            VALUES (
                1,
                'Docker Compose',
                'Flask successfully connected to MySQL!'
            )
            ON DUPLICATE KEY UPDATE
            topic = VALUES(topic),
            message = VALUES(message)
        """)

        connection.commit()

        cursor.execute(
            "SELECT id, topic, message FROM challenge_data"
        )

        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


@app.route("/")
def home():
    try:
        records = get_database_data()

        html = """
        <h1>Day 5: Python + MySQL + Docker</h1>
        <p>Flask application is running successfully!</p>
        <h2>Database Records</h2>
        <table border="1" cellpadding="10">
            <tr>
                <th>ID</th>
                <th>Topic</th>
                <th>Message</th>
            </tr>
        """

        for record in records:
            html += f"""
            <tr>
                <td>{record[0]}</td>
                <td>{record[1]}</td>
                <td>{record[2]}</td>
            </tr>
            """

        html += "</table>"
        return html

    except Error as error:
        return f"<h1>Database connection error</h1><p>{error}</p>", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
