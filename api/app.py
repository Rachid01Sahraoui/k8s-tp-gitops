import os
import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def db():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"]
    )


@app.get("/api/health")
def health():
    return "ok - GitOps TP8 v2"


@app.get("/api/visites")
def visites():
    with db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS visites(id serial, t timestamptz default now())"
        )
        conn.execute("INSERT INTO visites DEFAULT VALUES")
        n = conn.execute(
            "SELECT count(*) FROM visites"
        ).fetchone()[0]

    return jsonify(pod=os.environ.get("HOSTNAME"), visites=n)


@app.get("/api/cpu")
def cpu():
    return str(sum(i * i for i in range(2_000_000)))
