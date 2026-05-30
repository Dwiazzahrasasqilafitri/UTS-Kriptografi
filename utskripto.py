import hashlib
import json
import os

FILE_DATABASE = "database_user.json"

def muat_data():
    if os.path.exists(FILE_DATABASE):
        with open(FILE_DATABASE, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}

def simpan_data(data):
    with open(FILE_DATABASE, "w") as file:
        json.dump(data, file, indent=4)

def hitung_hash(password):
    password_bytes = password.encode('utf-8')
    hash_md5 = hashlib.md5(password_bytes).hexdigest()
    hash_sha256 = hashlib.sha256(password_bytes).hexdigest()
    return hash_md5, hash_sha256

def menu_registrasi():
    print("\n======================================")
    print("           REGISTRASI AKUN            ")
    print("======================================")
    username = input("Masukkan Username Baru : ").strip()
    
    database = muat_data()
    if username in database:
        print("❌ Gagal: Username tersebut sudah terdaftar!")
        return

    password_asli = input("Masukkan Password Baru : ")
    md5_res, sha256_res = hitung_hash(password_asli)
    
    print("\n[PROSES HASHING PASSWORD]")
    print(f"-> Password Asli      : {password_asli}")
    print(f"-> Hasil Hash MD5     : {md5_res}")
    print(f"-> Hasil Hash SHA-256 : {sha256_res}")
    print("--------------------------------------")
    
    database[username] = {
        "md5_hash": md5_res,
        "sha256_hash": sha256_res
    }
    
    simpan_data(database)
    print("✅ Registrasi Berhasil! Akun Anda telah disimpan.")

def menu_login():
    print("\n======================================")
    print("            LOGIN PENGGUNA            ")
    print("======================================")
    username = input("Username : ").strip()
    password_input = input("Password : ")
    
    database = muat_data()
    
    print("\n[PROSES VERIFIKASI LOGIN]")
    if username not in database:
        print("Checking... Username tidak terdaftar di sistem.")
        print("--------------------------------------")
        print("❌ Login Gagal: Username atau Password salah!")
        return
    
    hash_tersimpan = database[username]["sha256_hash"]
    _, hash_input_sha256 = hitung_hash(password_input)
    
    print(f"-> Hash Password Input    : {hash_input_sha256}")
    print(f"-> Hash Password Database : {hash_tersimpan}")
    
    if hash_input_sha256 == hash_tersimpan:
        print("-> Status Verifikasi      : Cocok (MATCH) ✅")
        print("--------------------------------------")
        print(f"🎉 Selamat Datang, {username}! Anda berhasil login.")
    else:
        print("-> Status Verifikasi      : Tidak Cocok (MISMATCH) ❌")
        print("--------------------------------------")
        print("❌ Login Gagal: Username atau Password salah!")

def main():
    while True:
        print("\n======================================")
        print(f"  SISTEM LOGIN SECURE ")
        print("======================================")
        print("1. Registrasi Akun Baru")
        print("2. Login Pengguna")
        print("3. Keluar Aplikasi")
        pilihan = input("Pilih Menu (1/2/3): ").strip()
        
        if pilihan == "1":
            menu_registrasi()
        elif pilihan == "2":
            menu_login()
        elif pilihan == "3":
            print("\nAplikasi ditutup. Terima kasih!")
            break
        else:
            print("⚠️ Pilihan menu tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()