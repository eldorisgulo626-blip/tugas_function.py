# =================================================================
# TUGAS: FUNCTION & MANIPULASI STRING
# Mahasiswa: Eldoris Putra Jaya Gulo
# Aturan: Tanpa Modul, Tanpa Import, Tanpa Menu Eksternal
# =================================================================

def reverse_per_kata(kalimat):
    """
    Tujuan: 
    Membalik setiap kata di dalam string kalimat tanpa mengubah urutan kata.
    
    Cara Kerja:
    1. Memecah kalimat menjadi list kata menggunakan .split().
    2. Membalik susunan huruf tiap kata menggunakan teknik slicing [::-1].
    3. Menggabungkan list kata kembali menjadi string tunggal lewat " ".join().
    """
    kata_kata = kalimat.split()
    kata_terbalik = [kata[::-1] for kata in kata_kata]
    return " ".join(kata_terbalik)


def urutkan_kalimat(kalimat, urutan):
    """
    Tujuan: 
    Mengurutkan kata-kata dalam kalimat berdasarkan pola indeks list tertentu.
    
    Cara Kerja:
    1. Memecah kalimat asal menjadi elemen list kata.
    2. Membuat kontainer list kosong yang ukurannya sama dengan jumlah kata.
    3. Memetakan kata asli ke indeks baru (nilai urutan - 1, karena indeks Python mulai dari 0).
    4. Menggabungkan struktur list bentukan baru menjadi string utuh.
    """
    kata_kata = kalimat.split()
    hasil_urut = [""] * len(kata_kata)
    
    for i in range(len(kata_kata)):
        posisi_baru = urutan[i] - 1
        hasil_urut[posisi_baru] = kata_kata[i]
        
    return " ".join(hasil_urut)


def ganti_vokal(kalimat, opsi):
    """
    Tujuan: 
    Mengganti huruf vokal spesifik menjadi simbol/angka berdasarkan opsi filter.
    
    Cara Kerja:
    1. Menyiapkan peta kamus vokal (a->4, i->1, u->|_|, e->3, o->0).
    2. Melakukan iterasi per karakter string.
    3. Jika opsi=1, konversi hanya menyasar huruf vokal kecil.
    4. Jika opsi=2, konversi hanya menyasar huruf vokal kapital.
    """
    vokal_kecil = {'a': '4', 'i': '1', 'u': '|_|', 'e': '3', 'o': '0'}
    vokal_besar = {'A': '4', 'I': '1', 'U': '|_|', 'E': '3', 'O': '0'}
    
    hasil_karakter = []
    
    for karakter in kalimat:
        if opsi == 1 and karakter in vokal_kecil:
            hasil_karakter.append(vokal_kecil[karakter])
        elif opsi == 2 and karakter in vokal_besar:
            hasil_karakter.append(vokal_besar[karakter])
        else:
            hasil_karakter.append(karakter)
            
    return "".join(hasil_karakter)


# =================================================================
# BAGIAN PENGUJIAN OTOMATIS (MENGGUNAKAN NAMA MAHASISWA)
# =================================================================
if __name__ == "__main__":
    print("--- HASIL EKSEKUSI PENGUJIAN TUGAS ---")
    print(f"Nama Mahasiswa: Eldoris Putra Jaya Gulo\n")
    
    # 1. Uji Coba Fungsi Reverse Per Kata
    print("1. Hasil Reverse Per Kata:")
    print(reverse_per_kata("AKU CINTA KAMU"))
    print("-" * 40)
    
    # 2. Uji Coba Fungsi Urutkan Kalimat
    print("2. Hasil Urutkan Kalimat:")
    print(urutkan_kalimat("HARI INI SEDANG BELAJAR PYTHON", [5, 1, 4, 3, 2]))
    print("-" * 40)
    
    # 3. Uji Coba Fungsi Ganti Vokal Opsi 1 (Hanya Vokal Kecil)
    print("3. Hasil Ganti Vokal Opsi 1 (Vokal Kecil):")
    print(ganti_vokal("Eldoris Putra Jaya Gulo", 1))
    print("-" * 40)
    
    # 4. Uji Coba Fungsi Ganti Vokal Opsi 2 (Hanya Vokal Kapital)
    print("4. Hasil Ganti Vokal Opsi 2 (Vokal Kapital):")
    print(ganti_vokal("Eldoris Putra Jaya Gulo", 2))
    print("=" * 40)