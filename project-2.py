class BankAccount:

    def __init__(self, pemilik, saldo_awal=0.0):
        self.pemilik = pemilik
        self.saldo = float(saldo_awal)

    def cek_saldo(self):
        print(f"\n[INFO SALDO] Pemilik: {self.pemilik} | Saldo: Rp{self.saldo:,.2f}")

    def setor(self, jumlah):
        if jumlah > 0:
            self.saldo += jumlah
            print(f"\n[SETOR] Berhasil menyetor Rp{jumlah:,.2f}")
            self.cek_saldo()
        else:
            print("\n[GAGAL] Jumlah setoran harus lebih besar dari 0.")

    def tarik(self, jumlah):
        if jumlah <= 0:
            print("\n[GAGAL] Jumlah penarikan harus lebih besar dari 0.")
        elif jumlah > self.saldo:
            print("\n[GAGAL] Penarikan ditolak. Saldo tidak mencukupi!")
        else:
            self.saldo -= jumlah
            print(f"\n[TARIK] Berhasil menarik Rp{jumlah:,.2f}")
            self.cek_saldo()


def main():
    print("=== SISTEM REKENING BANK ===")
    nama = input("Masukkan nama pemilik rekening: ").strip()
    akun = BankAccount(nama)

    while True:
        print("\n--- MENU UTAMA ---")
        print("1. Cek Saldo")
        print("2. Setor Saldo")
        print("3. Tarik Saldo")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            akun.cek_saldo()

        elif pilihan == "2":
            try:
                nominal = float(input("Masukkan nominal setoran: "))
                akun.setor(nominal)
            except ValueError:
                print("\n[ERROR] Masukkan angka yang valid.")

        elif pilihan == "3":
            try:
                nominal = float(input("Masukkan nominal penarikan: "))
                akun.tarik(nominal)
            except ValueError:
                print("\n[ERROR] Masukkan angka yang valid.")

        elif pilihan == "4":
            print(f"\nTerima kasih, {akun.pemilik}! Program selesai.")
            break

        else:
            print("\n[ERROR] Pilihan menu tidak valid.")


if __name__ == "__main__":
    main()