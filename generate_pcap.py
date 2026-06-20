import os
from scapy.all import sniff, wrpcap

# Identitas
nim_mhs = "23040700086"
folder_output = "evidence"

# Setup dictionary buat target pcap & jumlah paket
pcap_list = {
    f"PCAP01_{nim_mhs}.pcap": 30,
    f"PCAP02_{nim_mhs}.pcap": 50,
    f"PCAP03_{nim_mhs}.pcap": 70,
    f"PCAP04_{nim_mhs}.pcap": 90,
    f"PCAP05_{nim_mhs}.pcap": 100
}

# Cek folder storage, kalau belum ada dibikin dulu
if not os.path.exists(folder_output):
    os.makedirs(folder_output)

print("Proses sniffing dimulai... Silakan buka browser atau sosmed biar ada traffic.")

for nama_file, total_paket in pcap_list.items():
    path_simpan = os.path.join(folder_output, nama_file)
    print(f"Mengambil {total_paket} paket untuk file {nama_file}...")
    
    # Ambil paket data jaringan
    data_paket = sniff(count=total_paket)
    
    # Save ke folder
    wrpcap(path_simpan, data_paket)
    print(f"File {nama_file} aman disimpan.\n")

print("Selesai! Semua file PCAP sudah masuk ke folder evidence.")