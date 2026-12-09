import psycopg2

class DatabaseTerkaitError(Exception):
    pass

class Database:
    def __init__(self):
        self.__config = {
            "host": "localhost",
            "port": 5432,
            "dbname": "rental_db",
            "user": "postgres",
            "password": " ",  # <-- Pastikan tetap pakai password asli kamu
        }

    def __koneksi(self):
        return psycopg2.connect(**self.__config)

    def ambil(self, query, params=None):
        conn = self.__koneksi()
        try:
            with conn.cursor() as cur:
                cur.execute(query, params or ())
                return cur.fetchall()
        finally:
            conn.close()

    def jalankan(self, query, params=None):
        conn = self.__koneksi()
        try:
            with conn.cursor() as cur:
                cur.execute(query, params or ())
            conn.commit()
        except psycopg2.IntegrityError as e:
            conn.rollback()
            raise DatabaseTerkaitError("Data masih dipakai di tabel lain.") from e
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()