"""Permainan batu-gunting-kertas melawan komputer dengan skor."""

import random

PILIHAN = ("batu", "gunting", "kertas")

# Kunci mengalahkan nilai: batu mengalahkan gunting, dan seterusnya.
MENGALAHKAN = {
    "batu": "gunting",
    "gunting": "kertas",
    "kertas": "batu",
}


def tentukan_pemenang(pemain, komputer):
    """Kembalikan 'pemain', 'komputer', atau 'seri' untuk satu ronde."""
    if pemain == komputer:
        return "seri"
    if MENGALAHKAN[pemain] == komputer:
        return "pemain"
    return "komputer"


def tampilkan_skor(skor_pemain, skor_komputer, skor_seri):
    """Tampilkan skor sementara."""
    print(
        f"Skor: Pemain {skor_pemain} | Komputer {skor_komputer} | Seri {skor_seri}"
    )


def main():
    """Jalankan permainan sampai pemain mengetik 'keluar'."""
    skor_pemain = 0
    skor_komputer = 0
    skor_seri = 0
    ronde = 0

    print("=== Batu, Gunting, Kertas ===")
    print("Ketik batu, gunting, atau kertas untuk bermain.")
    print("Ketik keluar untuk berhenti.\n")

    while True:
        pilihan_pemain = input("Pilihanmu (batu/gunting/kertas/keluar): ").strip().lower()

        if pilihan_pemain == "keluar":
            break

        if pilihan_pemain not in PILIHAN:
            print("Pilihan tidak dikenal. Ketik batu, gunting, kertas, atau keluar.\n")
            continue

        # Komputer memilih secara acak.
        pilihan_komputer = random.choice(PILIHAN)
        ronde += 1

        print(f"\nRonde {ronde}")
        print(f"Kamu memilih: {pilihan_pemain}")
        print(f"Komputer memilih: {pilihan_komputer}")

        hasil = tentukan_pemenang(pilihan_pemain, pilihan_komputer)
        if hasil == "pemain":
            skor_pemain += 1
            print("Kamu menang ronde ini!")
        elif hasil == "komputer":
            skor_komputer += 1
            print("Komputer menang ronde ini!")
        else:
            skor_seri += 1
            print("Ronde ini seri!")

        tampilkan_skor(skor_pemain, skor_komputer, skor_seri)
        print()

    # Skor akhir ditampilkan setelah pemain keluar.
    print("\n=== Skor Akhir ===")
    tampilkan_skor(skor_pemain, skor_komputer, skor_seri)
    if skor_pemain > skor_komputer:
        print("Selamat, kamu menang!")
    elif skor_komputer > skor_pemain:
        print("Komputer menang. Coba lagi ya!")
    else:
        print("Hasil akhir seri!")
    print("Terima kasih sudah bermain!")


if __name__ == "__main__":
    main()
