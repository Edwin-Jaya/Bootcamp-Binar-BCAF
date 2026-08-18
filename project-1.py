import rich.box
from rich import print
from rich.progress import Progress
from rich.style import Style
from rich.table import Table
from rich.console import Console
from rich.table import Table
from rich.markdown import Markdown
import pyfiglet
from rich.text import Text

import time

with Progress() as progress:
    task = progress.add_task("HTS (High Credibility Todolist System) Loading...", total=100)
    for i in range(100):
        time.sleep(0.05)
        progress.update(task, advance=1)


SELECTED = Style(color="blue", bgcolor="white", bold=True)
headers = ["ID", "Nama Aktivitas"]
ascii_art = pyfiglet.figlet_format("APLIKASI TODO LIST", font="doom")

def tampilkan_menu(console):
    console.print(Text(ascii_art, style="bold magenta"))
    print("\n---:vampire:[bold magenta]Made by Edwin[/bold magenta]:vampire:---", locals())
    print("1. Lihat Tugas")
    print("2. Tambah Tugas")
    print("3. Ubah Tugas")
    print("4. Hapus Tugas")
    print("5. Keluar")
    
def membuat_tabel():
    table = Table(box=rich.box.MINIMAL)
    for i in range(len(headers)):
        table.add_column(headers[i])

    return table


def print_table(console, table, rows=[], selected=0):
    for i, row in enumerate(rows):
        if i == selected:
            table.add_row(str(i+1),row, style=SELECTED)
        else:
            table.add_row(str(i+1),row)

    console.print(table)

def main():
    todo_list = []
    console = Console()

    while True:
        tampilkan_menu(console)
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            if not todo_list:
                print("\nDaftar tugas masih kosong.")
            else:
                print("\n")
                markdown = Markdown("# *DAFTAR TUGAS* ")
                console.print(markdown)
                tabel = membuat_tabel()
                print_table(console, tabel, todo_list) 
                markdown = Markdown("# *Segera kerjakan tugas mu* ")
                console.print(markdown)
                print("\n")
                print("=================================="*25)

        elif pilihan == "2":
            tugas_baru = input("\nMasukkan tugas baru: ").strip()
            if tugas_baru:
                todo_list.append(tugas_baru)
                print(f"'{tugas_baru}' berhasil ditambahkan.")
            else:
                print("Tugas tidak boleh kosong.")

        elif pilihan == "3":
            if not todo_list:
                print("\nDaftar tugas masih kosong.")
                continue

            print("\nDaftar Tugas:")
            for i, tugas in enumerate(todo_list, start=1):
                print(f"{i}. {tugas}")

            try:
                nomor = int(input("\nNomor tugas yang ingin diubah: "))
                if 1 <= nomor <= len(todo_list):
                    teks_baru = input("Masukkan teks tugas baru: ").strip()
                    if teks_baru:
                        todo_list[nomor - 1] = teks_baru
                        print("Tugas berhasil diperbarui.")
                    else:
                        print("Teks tugas tidak boleh kosong.")
                else:
                    print("Nomor tugas tidak ditemukan.")
            except ValueError:
                print("Masukkan angka yang valid.")

        elif pilihan == "4":
            if not todo_list:
                print("\nDaftar tugas masih kosong.")
                continue

            print("\nDaftar Tugas:")
            for i, tugas in enumerate(todo_list, start=1):
                print(f"{i}. {tugas}")

            try:
                nomor = int(input("\nNomor tugas yang ingin dihapus: "))
                if 1 <= nomor <= len(todo_list):
                    tugas_dihapus = todo_list.pop(nomor - 1)
                    print(f"'{tugas_dihapus}' berhasil dihapus.")
                else:
                    print("Nomor tugas tidak ditemukan.")
            except ValueError:
                print("Masukkan angka yang valid.")

        elif pilihan == "5":
            print("\nTerima kasih! Program selesai.")
            break

        else:
            print("\nPilihan tidak valid. Silakan masukkan angka 1-5.")


if __name__ == "__main__":
    main()