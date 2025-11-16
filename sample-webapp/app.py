from flask import Flask
import os
import pymysql

app = Flask(__name__)

@app.route("/")
def index():
    host = os.environ.get("DB_HOST")
    user = os.environ.get("DB_USER")
    password = os.environ.get("DB_PASS")
    db_name = os.environ.get("DB_NAME", "sampledb")

    try:
        conn = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=db_name,
            connect_timeout=3
        )
        conn.close()
        db_status = "DB Connection OK!"
    except Exception as e:
        db_status = f"DB Connection Error: {e}"

    return f"""
    <h2>Flask App Running!</h2>
    <p>DB_HOST: {host}</p>
    <p>DB_USER: {user}</p>
    <p>STATUS: {db_status}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
