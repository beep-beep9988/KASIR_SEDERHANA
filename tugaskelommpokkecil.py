print('SELAMAT DATANG DI STRUK BELANJA')
print('''
      LIST BARANG : 
      1.kopi:18000
      2.telur:5000
      3.kol:9000''')
nama = input('MASUKKAN NAMA ANDA : ')
barang = {'kopi':18000 , 'telur':5000 , 'kol':9000}
keranjang = {}
while True:
            try:
                pilihan = input('PILIH BARANG YANG MAU DI BELI,KETIK SELESAI UNTUK BERHENTI: ').strip().lower()
            except ValueError:
                print('SILAHKAN PILIH BARANG YANG TERSEDIA')
            if pilihan == 'selesai':
                break
            if pilihan not in barang :
                print('BARANG TIDAK TERSEDIA')
                continue
            try:
                jumlah_barang = int(input('JUMLAH BARANG YANG MAU DI BELI: '))
            except ValueError:
                print('MASUKKAN ANGKA')
                continue
            keranjang[pilihan] = keranjang.get(pilihan,0) + jumlah_barang
            print(f'{jumlah_barang} {pilihan} DIMASUKKAN KE KERANJANG')
            
print('----'* 30 )
total_harga = 0
for item, jumlah in keranjang.items():
    harga = barang[item]
    subtotal = harga * jumlah
    total_harga += subtotal
    print(f'Nama pelanggan: {nama} , barang: {item},jumlah: {jumlah}')
print(f'TOTAL :{total_harga}')