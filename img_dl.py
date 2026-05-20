# Ishga tushirishdan oldin: pip install requests
import requests

url = input("🖼️ Yuklamoqchi bo'lgan rasm havolasini (link) kiriting: ")
nomi = input("Rasmga nom bering (masalan: rasmim): ") + ".jpg"

print("⏳ Rasm yuklanmoqda...")
try:
    res = requests.get(url)
    if res.ok:
        with open(nomi, 'wb') as f:
            f.write(res.content)
        print(f"✅ Rasm muvaffaqiyatli saqlandi: {nomi}")
    else:
        print("❌ Havola noto'g'ri yoki rasm topilmadi.")
except Exception as e:
    print(f"⚠️ Xatolik: {e}")