import sqlite3

DB_NAME = "marinastok.db"


def baglanti_al():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def tablolari_olustur():
    conn = baglanti_al()
    cur = conn.cursor()

    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS parts (
            parca_kodu TEXT PRIMARY KEY,
            parca_adi TEXT NOT NULL,
            birim_fiyat REAL NOT NULL CHECK(birim_fiyat > 0),
            tedarik_suresi_gun INTEGER NOT NULL CHECK(tedarik_suresi_gun >= 0),
            abc_sinifi TEXT,
            xyz_sinifi TEXT
        )
    """)

    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stock_movements (
            hareket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            parca_kodu TEXT NOT NULL,
            tarih TEXT NOT NULL,
            islem_turu TEXT NOT NULL,
            miktar REAL NOT NULL CHECK(miktar > 0),
            FOREIGN KEY (parca_kodu) REFERENCES parts(parca_kodu)
        )
    """)

    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS policy_results (
            sonuc_id INTEGER PRIMARY KEY AUTOINCREMENT,
            parca_kodu TEXT NOT NULL,
            donem TEXT NOT NULL,
            emniyet_stogu REAL,
            rop REAL,
            eoq REAL,
            tahmini_stok REAL,
            FOREIGN KEY (parca_kodu) REFERENCES parts(parca_kodu)
        )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    tablolari_olustur()
    print("Tablolar başarıyla oluşturuldu.")