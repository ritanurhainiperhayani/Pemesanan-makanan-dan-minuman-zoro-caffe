
import sqlite3
import os

LOKASI_DATABASE = os.path.join(
    os.path.dirname(__file__),
    "zoro_cafe.db"
)


def koneksi_database():
    koneksi = sqlite3.connect(LOKASI_DATABASE)
    koneksi.row_factory = sqlite3.Row
    koneksi.execute("PRAGMA foreign_keys = ON")
    return koneksi


def tambah_kolom_jika_belum_ada(koneksi, tabel, kolom, tipe):
    daftar_kolom = [
        baris["name"]
        for baris in koneksi.execute(
            f"PRAGMA table_info({tabel})"
        ).fetchall()
    ]

    if kolom not in daftar_kolom:
        koneksi.execute(
            f"ALTER TABLE {tabel} ADD COLUMN {kolom} {tipe}"
        )


def buat_tabel():
    koneksi = koneksi_database()

    try:
        # TABEL PENGGUNA
        koneksi.execute("""
            CREATE TABLE IF NOT EXISTS pengguna (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                no_hp TEXT NOT NULL,
                password TEXT NOT NULL,
                tanggal_daftar TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pengguna",
            "role",
            "TEXT DEFAULT 'pelanggan'"
        )

        # TABEL PESANAN
        koneksi.execute("""
            CREATE TABLE IF NOT EXISTS pesanan (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pengguna_id INTEGER,
                alamat TEXT NOT NULL DEFAULT '',
                wilayah TEXT NOT NULL DEFAULT '',
                metode_pembayaran TEXT NOT NULL DEFAULT 'COD',
                subtotal INTEGER NOT NULL DEFAULT 0,
                ongkir INTEGER DEFAULT 0,
                total INTEGER NOT NULL DEFAULT 0,
                status TEXT DEFAULT 'Menunggu Konfirmasi',
                tanggal_pesanan TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (pengguna_id) REFERENCES pengguna(id)
            )
        """)

        # PENYESUAIAN KOLOM PESANAN LAMA
        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "wilayah",
            "TEXT NOT NULL DEFAULT ''"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "metode_pembayaran",
            "TEXT NOT NULL DEFAULT 'COD'"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "ongkir",
            "INTEGER DEFAULT 0"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "status",
            "TEXT DEFAULT 'Menunggu Konfirmasi'"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "alamat",
            "TEXT NOT NULL DEFAULT ''"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "subtotal",
            "INTEGER NOT NULL DEFAULT 0"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "pesanan",
            "total",
            "INTEGER NOT NULL DEFAULT 0"
        )

        # TABEL DETAIL PESANAN
        koneksi.execute("""
            CREATE TABLE IF NOT EXISTS detail_pesanan (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pesanan_id INTEGER NOT NULL,
                nama_produk TEXT NOT NULL,
                harga INTEGER NOT NULL,
                jumlah INTEGER NOT NULL,
                subtotal INTEGER NOT NULL,
                FOREIGN KEY (pesanan_id) REFERENCES pesanan(id)
            )
        """)

        # PENYESUAIAN KOLOM DETAIL PESANAN
        tambah_kolom_jika_belum_ada(
            koneksi,
            "detail_pesanan",
            "suhu",
            "TEXT DEFAULT ''"
        )

        tambah_kolom_jika_belum_ada(
            koneksi,
            "detail_pesanan",
            "catatan",
            "TEXT DEFAULT ''"
        )

        koneksi.commit()

    except Exception:
        koneksi.rollback()
        raise

    finally:
        koneksi.close()
