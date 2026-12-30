import logging
import os

import psycopg
from flask import Flask

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)


def query(sql):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        return conn.execute(sql).fetchall()


@app.get("/")
def home():
    app.logger.info("Halaman utama dibuka")
    return "Aplikasi jalan\n"


@app.get("/produk")
def produk():
    rows = query("SELECT g, 'Produk ' || g FROM generate_series(1, 5) AS g")
    return {"produk": [{"id": r[0], "nama": r[1]} for r in rows]}


@app.get("/lambat")
def lambat():
    app.logger.warning("Menjalankan query lambat")
    query("SELECT 1")
    return "Selesai, tapi lama\n"


@app.get("/error")
def error():
    app.logger.error("Sengaja dibuat error")
    raise RuntimeError("Contoh error untuk latihan")

@app.get("/orders")
def orders():
    rows = query("SELECT count(*), sum(total) FROM orders WHERE customer_id = 42")
    return {"jumlah": rows[0][0], "total": rows[0][1]}