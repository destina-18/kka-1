# Membuat fungsi untuk menghitung luas dan keliling persegi panjang
def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

# Contoh penggunaan fungsi
p = 8   
l = 4   

luas, keliling = persegi_panjang(p, l)
print(f"Panjang = {p}, Lebar = {l}")
print("Luas persegi panjang:", luas)
print("Keliling persegi panjang:", keliling)
