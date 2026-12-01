import sys
from scapy.all import rdpcap, TCP, IP

def extract_mqtt_topic(payload: bytes) -> str | None:
    """
    Parse le payload TCP brut pour extraire le topic MQTT.
    Fonctionne pour les paquets PUBLISH (type 0x30).
    """
    try:
        # Un paquet MQTT PUBLISH commence par 0x3X (type 3 = PUBLISH)
        if len(payload) < 4:
            return None

        first_byte = payload[0]
        mqtt_type = (first_byte >> 4) & 0x0F

        # Type 3 = MQTT PUBLISH
        if mqtt_type != 3:
            return None

        # Décoder la longueur restante (Remaining Length, encodage variable)
        index = 1
        multiplier = 1
        remaining_length = 0
        while index < len(payload):
            byte = payload[index]
            remaining_length += (byte & 0x7F) * multiplier
            multiplier *= 128
            index += 1
            if (byte & 0x80) == 0:
                break

        if index >= len(payload):
            return None

        # Lire la longueur du topic (2 octets big-endian)
        topic_len = (payload[index] << 8) | payload[index + 1]
        index += 2

        if index + topic_len > len(payload):
            return None

        # Extraire le topic
        topic = payload[index:index + topic_len].decode("utf-8", errors="ignore")
        return topic if topic.strip() else None

    except Exception:
        return None


def extract_topics_from_pcap(pcap_file: str) -> None:
    print(f"\n📂 Lecture du fichier : {pcap_file}\n")

    try:
        packets = rdpcap(pcap_file)
    except Exception as e:
        print(f"❌ Erreur lors de la lecture du fichier : {e}")
        sys.exit(1)

    found = 0

    for i, packet in enumerate(packets):
        if not (packet.haslayer(IP) and packet.haslayer(TCP)):
            continue

        src_port = packet[TCP].sport
        dst_port = packet[TCP].dport

        # Filtrer sur le port MQTT standard (1883) ou MQTT over TLS (8883)
        if src_port not in (1883, 8883) and dst_port not in (1883, 8883):
            continue

        if not packet[TCP].payload:
            continue

        payload = bytes(packet[TCP].payload)
        topic = extract_mqtt_topic(payload)

        if topic:
            found += 1
            src_ip = packet[IP].src
            dst_ip = packet[IP].dst
            print(f"  [Paquet #{i+1}] {src_ip}:{src_port} → {dst_ip}:{dst_port}")
            print(f"  └─ 📌 Topic : {topic}\n")

    if found == 0:
        print("⚠️  Aucun topic MQTT PUBLISH trouvé dans ce fichier.")
    else:
        print(f"✅ {found} topic(s) extrait(s) au total.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python extract_topics.py <fichier.pcap>")
        sys.exit(1)

    extract_topics_from_pcap(sys.argv[1])
