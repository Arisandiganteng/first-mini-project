pemasukan = []
pengeluaran = []
import datetime

while True:
    try:
        print("\n===aplikasi catatan keuangan===")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Semua Catatan keuangan")
        print("4. Total Pemasukan dan Pengeluaran")
        print("5. Keluar")
        menu = int(input("Masukan Menu: "))
    except ValueError:
        print("masukan angka 1-5")


    if menu == 1:
        waktu_transaksi = datetime.datetime.now()
        keterangan = input("Masukan keterangan: ") .strip()
        jumlah = int(input("Masukan jumlah uang: ") .strip())

        pemasukan.append({
            "tanggal": waktu_transaksi.strftime("%d-%m-%Y %H:%M:%S"),
            "keterangan": keterangan,
            "jumlah": jumlah
        })
        print("✅ pemasukan berhasil di tambahkan")
        
    elif menu == 2:
        waktu_transaksi = datetime.datetime.now()
        keterangan = input("Masukan keterangan: ") .strip()
        jumlah = int(input("Masukan jumlah uang: ") .strip())

        pengeluaran.append({
            "tanggal": waktu_transaksi.strftime("%d-%m-%Y %H:%M:%S"),
            "keterangan": keterangan,
            "jumlah": jumlah
        })
        print("✅ pengeluaran berhasil di tambahkan")
        

    elif menu == 3:
        print("\n===Daftar Pemasukan===")
        if pemasukan:
            for p in pemasukan:
                print(f"{p['tanggal']} | {p['keterangan']} | {p['jumlah']}")

        else: 
            print("belum ada pemasukan")
        
        print("\n===Daftar Pengeluaran===")
        if pengeluaran:
            for e in pengeluaran:
                print(f"{e['tanggal']} | {e['keterangan']} | {e['jumlah']}")

        else: 
            print("belum ada pengeluaran")
        

    elif menu == 4:
        total_pemasukan = sum(p["jumlah"] for p in pemasukan)
        total_pengeluaran = sum(e["jumlah"] for e in pengeluaran)
        saldo_tersisa = total_pemasukan - total_pengeluaran
        
        print(f"\n===laporan keuangan===")
        print(f"Total pemasukan: {total_pemasukan}")
        print(f"total pengeluaran: {total_pengeluaran}")
        print(f"sisa saldo: {saldo_tersisa}")
        

    elif menu == 5:
        print("Keluar dari program. Sampai jumpa 👋")
        break

