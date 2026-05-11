import random
import math

# --- BAB 6: UJI KEPRIMAAN ---
def is_prime(n):
    if n < 2: 
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0: 
            return False
    return True

# Fungsi mencari bilangan prima acak
def generate_prime(min_val=11, max_val=50):
    prime = random.randint(min_val, max_val)
    while not is_prime(prime):
        prime = random.randint(min_val, max_val)
    return prime

# --- BAB 5 & 4: INVERS MODULO DENGAN ITERASI ---
def mod_inverse(e, phi):
    for d in range(2, phi):
        if (d * e) % phi == 1:
            return d
    raise ValueError("Invers modulo tidak ditemukan")

# --- PEMBANGKITAN KUNCI RSA ---
def generate_keypair():
    p = generate_prime()
    q = generate_prime()
    while p == q: # Pastikan p dan q berbeda
        q = generate_prime()

    n = p * q
    phi = (p - 1) * (q - 1)

    # Pilih e (kunci publik) dimana gcd(e, phi) = 1
    e = random.randrange(2, phi)
    while math.gcd(e, phi) != 1:
        e = random.randrange(2, phi)

    # Cari d (kunci privat)
    d = mod_inverse(e, phi)
    
    return ((e, n), (d, n))

# --- BAB 3 & 5: FUNGSI ENKRIPSI ---
def encrypt(pk, plaintext):
    e, n = pk
    # Mengubah karakter ke ASCII, lalu dipangkatkan e modulo n
    cipher = [(ord(char) ** e) % n for char in plaintext]
    return cipher

# --- BAB 3 & 5: FUNGSI DEKRIPSI ---
def decrypt(pk, ciphertext):
    d, n = pk
    # Mendekripsi angka kembali ke karakter ASCII
    plain = [chr((char ** d) % n) for char in ciphertext]
    return ''.join(plain)

# ==========================================
# EKSEKUSI PROGRAM
# ==========================================
print("=== SIMULASI RSA ===")
public_key, private_key = generate_keypair()
print(f"Kunci Publik (e, n) : {public_key}")
print(f"Kunci Privat (d, n) : {private_key}")

pesan_asli = "HALO"
print(f"\nPlaintext: {pesan_asli}")

teks_sandi = encrypt(public_key, pesan_asli)
print(f"Ciphertext (Array Int): {teks_sandi}")

teks_kembali = decrypt(private_key, teks_sandi)
print(f"Hasil Dekripsi: {teks_kembali}")
