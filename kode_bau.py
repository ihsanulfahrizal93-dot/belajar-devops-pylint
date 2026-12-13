"""Contoh perbaikan dari kode_bau.py agar lolos quality gate Pylint."""

import math
from dataclasses import dataclass


NILAI_AWAL = 10


@dataclass
class Nilai:
    """Kumpulan nilai yang dipakai oleh fungsi hitung_nilai."""

    nilai_a: bool
    nilai_b: bool
    nilai_c: object
    nilai_d: float
    nilai_e: list
    nilai_f: float


def hitung_nilai(data: Nilai):
    """Menghitung nilai akhir dari kumpulan data.

    Args:
        data: Objek Nilai berisi enam nilai masukan.

    Returns:
        Hasil perhitungan, atau None bila kondisi tidak terpenuhi.
    """
    if data.nilai_a and not data.nilai_b and data.nilai_c is None:
        hasil = math.fsum([data.nilai_e[0], data.nilai_f, data.nilai_d, NILAI_AWAL])
        print(f"Hasil perhitungan: {hasil}")
        return hasil
    return None


def main():
    """Fungsi utama program."""
    contoh = Nilai(True, False, None, 1, [2], 3)
    hitung_nilai(contoh)


if __name__ == "__main__":
    main()
