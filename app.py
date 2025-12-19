import requests

# 1. Input dari user
kota = input("Masukkan nama kota: ")
tanggal = input("Tanggal (format: DD-MM-YYYY): ")
print("---------------------------------")
print(f"Kota: {kota}")
print(f"Tanggal: {tanggal}")

# 2. Kirim request ke API
url = f"https://api.aladhan.com/v1/timingsByCity/{tanggal}?city={kota}&country=Indonesia&method=5"
response = requests.get(url)

# 3. Ambil data JSON langsung
data_json = response.json()
jadwal_sholat = data_json["data"]["timings"]

# 4. Tampilkan jadwal sholat dalam format tabel sederhana
print("\n-------------- JADWAL SHOLAT --------------")

# Header tabel
print(f"{'WAKTU SHOLAT':<15} {'JAM':<10}")
print("-" * 27)

# Data sholat
sholat_items = ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"]

for item in sholat_items:
    waktu = jadwal_sholat[item]
    print(f"{item:<15} {waktu:<10}")

print("-------------------------------------------")