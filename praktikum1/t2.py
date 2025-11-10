belanja = ["beras", "minyak", "telur"]

def tambah_item(daftar, item):
    daftar.append(item)

tambah_item(belanja, "gula")
tambah_item(belanja, "kopi")

print("Daftar belanja:")
for item in belanja:
    print("-", item)
