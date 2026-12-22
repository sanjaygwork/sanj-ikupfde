import os
from datetime import datetime, date

import oracledb
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, abort

load_dotenv()

app = Flask(__name__)

NAV = [
    ("dashboard", "Dashboard"),
    ("claims", "Claims"),
    ("transactions", "Transactions"),
    ("customers", "Customers"),
    ("policies", "Policies"),
]


def get_connection():
    # python-oracledb thin mode: no Oracle Client install required.
    return oracledb.connect(
        user=os.environ["ORACLE_USER"],
        password=os.environ["ORACLE_PASSWORD"],
        dsn=os.environ["ORACLE_DSN"],  # e.g. localhost:1521/XEPDB1
    )


def jsonable(v):
    if isinstance(v, (datetime, date)):
        return v.strftime("%Y-%m-%d %H:%M:%S")
    return v


@app.route("/")
def home():
    return render_template("page.html", nav=NAV, active="claims", page="claims")


@app.route("/<page>")
def page(page):
    if page not in dict(NAV):
        abort(404)
    return render_template("page.html", nav=NAV, active=page, page=page)


@app.route("/api/claims/<claim_id>")
def get_claim(claim_id):
    claim_id = claim_id.strip()
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM claims WHERE claim_id = :id", id=claim_id)
                cols = [d[0] for d in cur.description]
                rows = cur.fetchall()
    except KeyError as e:
        return jsonify(error=f"Missing environment setting: {e}. See .env.example"), 500
    except oracledb.Error as e:
        return jsonify(error=f"Database error: {e}"), 500

    if not rows:
        return jsonify(error=f"No claim found with CLAIM_ID '{claim_id}'"), 404
    return jsonify(
        fields=cols,
        claims=[{c: jsonable(v) for c, v in zip(cols, r)} for r in rows],
    )


if __name__ == "__main__":
    app.run(
        host=os.getenv("APP_HOST", "127.0.0.1"),
        port=int(os.getenv("APP_PORT", "5000")),
        debug=os.getenv("APP_DEBUG", "0") == "1",
    )
