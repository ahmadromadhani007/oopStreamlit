import psycopg2

class Database:
    def __init__(self):
        self.__config = {
            "host": "localhost",
            "port": 5432,
            "dbname": "rental_db",
            "user": "postgres",
            "password": " ",
        }

    def __koneksi(self):
        return psycopg2.connect(**self.__config)


    def ambil(self, sql, params=None):
        conn = self.__koneksi()
        try:
            cur = conn.cursor()
            cur.execute(sql, params)
            return cur.fetchall()
        finally:
            conn.close()

    def jalankan(self, sql, params=None):
        conn = self.__koneksi()
        try:
            cur = conn.cursor()
            cur.execute(sql, params)
            conn.commit()
        finally:
            conn.close()
