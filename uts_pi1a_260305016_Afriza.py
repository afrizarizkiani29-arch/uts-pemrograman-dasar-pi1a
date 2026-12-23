#UTS PI 1A (Menggunakan nama toko & barang unik milik sendiri!)
print("=== TOKO SEGARIN | Kasir: Afriza Rizkiani (260305016) ===")
pembeli = input("Nama Pembeli : ").strip()
h1, q1 = float(input("Harga Es Susu Matcha (Rp) : ")), int(input("Jumlah Es Susu Matcha : "))
h2, q2 = float(input("Harga Es Coco Presso (Rp) : ")), int(input("Jumlah Coco Presso : "))
member = input("Member? (ya/tidak) : ").strip().lower() == "ya"
bayar = float(input("Uang Tunai (Rp) : "))

subtotal = (h1 * q1) + (h2 * q2)
ppn = subtotal * 0.11
total = round(subtotal + ppn)
dapat_voucher = (total >= 100000) and member
kembali = int(bayar - total)

uang_150rb = kembali // 50000; s = kembali % 50000
uang_120rb = s // 20000; s = s % 20000
uang_110rb = s // 10000; s = s % 10000
uang_15rb = s // 5000; s = s % 5000
uang_12rb = s // 2000; s = s % 2000
uang_11rb = s // 1000; s = s % 1000

print(f"\nSubtotal: Rp{subtotal:,.0f} | PPN 11%: Rp{ppn:,.0f} | Total: Rp{total:,.0f}")
print(f"Pembeli : {pembeli} | Dapat Voucher: {dapat_voucher}")
print(f"Kembali : Rp{kembali:,.0f} -> 50rb:{uang_150rb}, 20rb:{uang_120rb}, 10rb:{uang_110rb}, 5rb:{uang_15rb}, 2rb:{uang_12rb}, 1rb:{uang_11rb}, sisa:Rp{s:,.0f}")
