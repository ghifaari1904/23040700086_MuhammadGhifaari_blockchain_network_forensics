import hashlib
import os
import time
from scapy.all import rdpcap


class Blok:

    def __init__(
        self, index, timestamp, nama_file, total_paket, hash_bukti, prev_hash
    ):
        self.index = index
        self.timestamp = timestamp
        self.nama_file = nama_file
        self.total_paket = total_paket
        self.hash_bukti = hash_bukti
        self.prev_hash = prev_hash
        self.hash_blok = self.hitung_hash_blok()

    def hitung_hash_blok(self):
        # Gabungkan semua data di dalam blok untuk di-hash
        isi_blok = (
            str(self.index)
            + str(self.timestamp)
            + str(self.nama_file)
            + str(self.total_paket)
            + str(self.hash_bukti)
            + str(self.prev_hash)
        )
        return hashlib.sha256(isi_blok.encode("utf-8")).hexdigest()


class Blockchain:

    def __init__(self):
        self.rantai = []
        self.bikin_genesis_blok()

    def bikin_genesis_blok(self):
        # Blok pertama dalam blockchain
        genesis = Blok(
            index=0,
            timestamp=time.time(),
            nama_file="Genesis Block",
            total_paket=0,
            hash_bukti="0",
            prev_hash="0",
        )
        self.rantai.append(genesis)

    def ambil_blok_terakhir(self):
        return self.rantai[-1]

    def tambah_blok_baru(self, nama_file, total_paket, hash_bukti):
        blok_sebelumnya = self.ambil_blok_terakhir()
        blok_baru = Blok(
            index=len(self.rantai),
            timestamp=time.time(),
            nama_file=nama_file,
            total_paket=total_paket,
            hash_bukti=hash_bukti,
            prev_hash=blok_sebelumnya.hash_blok,
        )
        self.rantai.append(blok_baru)

    def cek_validitas_rantai(self):
        # Loop untuk validasi kecocokan hash dari awal sampai akhir
        for i in range(1, len(self.rantai)):
            blok_sekarang = self.rantai[i]
            blok_lalu = self.rantai[i - 1]

            # Cek apakah data di dalam blok ada yang berubah
            if blok_sekarang.hash_blok != blok_sekarang.hitung_hash_blok():
                print(f"[!] Data pada Blok ke-{blok_sekarang.index} berubah!")
                return False

            # Cek apakah sambungan ke blok sebelumnya valid
            if blok_sekarang.prev_hash != blok_lalu.hash_blok:
                print(
                    f"[!] Sambungan rantai terputus pada Blok ke-{blok_sekarang.index}!"
                )
                return False

        return True


def hitung_sha256_file(path_file):
    # Fungsi untuk menghitung hash SHA-256 asli dari file PCAP
    sha256 = hashlib.sha256()
    with open(path_file, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


# ==================== RUN PROGRAM ====================
if __name__ == "__main__":
    bc = Blockchain()
    nim_kamu = "23040700086"
    folder_pcap = "evidence"

    list_pcap = [
        f"PCAP01_{nim_kamu}.pcap",
        f"PCAP02_{nim_kamu}.pcap",
        f"PCAP03_{nim_kamu}.pcap",
        f"PCAP04_{nim_kamu}.pcap",
        f"PCAP05_{nim_kamu}.pcap",
    ]

    print("--- PROSES MEMBACA PCAP & MELEMPAR KE BLOCKCHAIN ---")

    for file in list_pcap:
        path_lengkap = os.path.join(folder_pcap, file)

        if os.path.exists(path_lengkap):
            # 1. Hitung ukuran file (bytes)
            ukuran_file = os.path.getsize(path_lengkap)

            # 2. Hitung SHA-256 dari file pcap
            hash_pcap = hitung_sha256_file(path_lengkap)

            # 3. Hitung jumlah paket asli di dalam file menggunakan scapy
            try:
                baca_paket = rdpcap(path_lengkap)
                jumlah_paket = len(baca_paket)
            except:
                jumlah_paket = 0

            # Cetak output data ke terminal (Untuk Soal No. 2)
            print(f"Nama File    : {file}")
            print(f"Jumlah Paket : {jumlah_paket} paket")
            print(f"Ukuran File  : {ukuran_file} bytes")
            print(f"SHA-256 Hash : {hash_pcap}")
            print("-" * 50)

            # Masukkan data ke blockchain (Untuk Soal No. 3)
            bc.tambah_blok_baru(
                nama_file=file, total_paket=jumlah_paket, hash_bukti=hash_pcap
            )
        else:
            print(f"[!] File {file} tidak ada di folder {folder_pcap}")

    print("\n--- STRUKTUR BLOCKCHAIN YANG TERBENTUK ---")
    for blok in bc.rantai:
        print(f"Blok #{blok.index}")
        print(f" File Bukti  : {blok.nama_file}")
        print(f" Total Paket : {blok.total_paket}")
        print(f" Hash Bukti  : {blok.hash_bukti}")
        print(f" Prev Hash   : {blok.prev_hash}")
        print(f" Hash Blok   : {blok.hash_blok}")
        print("-" * 50)

    # Jalankan fungsi Validasi (Untuk Soal No. 4)
    print("\n--- HASIL VALIDASI BLOCKCHAIN ---")
    if bc.cek_validitas_rantai():
        print("Blockchain Validation : VALID")
    else:
        print("Blockchain Validation : INVALID")