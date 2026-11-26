# A. Luas persegi panjang
def luas_persegi_panjang(panjang,lebar):
    return panjang * lebar

p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))

print("Luas persegi panjang adalah ", luas_persegi_panjang(p, l))

# B. Volume persegi panjang
def volume_persegi_panjang(panjang,lebar,tinggi):
    return panjang * lebar * tinggi

p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))
t =  float(input("Masukkan tinggi: "))

print("Volume persegi panjang adalah ", volume_persegi_panjang(p,l,t))

# C. Luas lingkaran
def luas_lingkaran (jari):
    phi = 3.14
    return phi * (jari*jari)

jari = float(input("Masukkan jari-jari: "))

print("Luas lingkaran adalah ", luas_lingkaran(jari))

# D. Volume bola
def volume_bola(jari):
    phi = 3.14
    return 3/4 * phi * (jari*jari*jari)

jari = float(input("Masukkan jari-jari: "))

print("Volume bola adalah ", volume_bola(jari))
