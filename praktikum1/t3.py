# a. Buat dictionary harga belanjaan
harga_belanja = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

print("Daftar harga belanjaan:")
for barang, harga in harga_belanja.items():
    print(f"- {barang}: Rp{harga}")

# b. Hitung total harga belanjaan
total_harga = sum(harga_belanja.values())
print("\nTotal harga semua belanjaan: Rp", total_harga)
