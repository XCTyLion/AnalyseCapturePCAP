from scapy.all import rdpcap, IP, TCP, UDP, Raw
import csv
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from collections import defaultdict
import warnings
warnings.filterwarnings("ignore")

# -------------------------
# 1️⃣ Extraction des paquets PCAP et génération du CSV
# -------------------------
pcap_file = "case001.pcap"   # ← adapte le chemin si besoin
csv_file  = "case001_dataset.csv"

print("⏳ Lecture du PCAP (fichier lourd, patiente ~30s)...")
packets = rdpcap(pcap_file)
print(f"✅ {len(packets)} paquets chargés.")

# IP de l'attaquant et du DC identifiés lors de l'analyse
ATTACKER_IP = "194.61.24.102"
DC_IP       = "10.42.85.10"
INTERNAL_SUSPECT = "10.42.85.115"
RDP_PORT    = 3389

# -------------------------
# Construction du CSV enrichi
# -------------------------
with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow([
        "timestamp", "src_ip", "dst_ip",
        "src_port", "dst_port",
        "packet_length", "payload_size",
        "is_rdp", "is_rdp_bruteforce",
        "is_attacker", "is_internal_suspect",
        "proto"
    ])

    for pkt in packets:
        if not pkt.haslayer(IP):
            continue

        src_ip  = pkt[IP].src
        dst_ip  = pkt[IP].dst
        length  = len(pkt)
        ts      = float(pkt.time)

        src_port = dst_port = ""
        payload_size = 0
        proto = "other"
        is_rdp = is_rdp_bf = 0

        if pkt.haslayer(TCP):
            src_port = pkt[TCP].sport
            dst_port = pkt[TCP].dport
            proto = "tcp"
            if src_port == RDP_PORT or dst_port == RDP_PORT:
                is_rdp = 1
            # Signature brute-force : src externe → DC port 3389
            if (src_ip == ATTACKER_IP and dst_ip == DC_IP
                    and dst_port == RDP_PORT):
                is_rdp_bf = 1
        elif pkt.haslayer(UDP):
            src_port = pkt[UDP].sport
            dst_port = pkt[UDP].dport
            proto = "udp"

        if pkt.haslayer(Raw):
            payload_size = len(pkt[Raw].load)

        is_attacker         = 1 if src_ip == ATTACKER_IP or dst_ip == ATTACKER_IP else 0
        is_internal_suspect = 1 if src_ip == INTERNAL_SUSPECT or dst_ip == INTERNAL_SUSPECT else 0

        writer.writerow([
            ts, src_ip, dst_ip, src_port, dst_port,
            length, payload_size,
            is_rdp, is_rdp_bf,
            is_attacker, is_internal_suspect,
            proto
        ])

print(f"✅ CSV généré : {csv_file}")

# -------------------------
# 2️⃣ Lecture + nettoyage
# -------------------------
df = pd.read_csv(csv_file, sep=";")
df["timestamp"] = pd.to_numeric(df["timestamp"], errors="coerce")
df["src_port"]  = pd.to_numeric(df["src_port"],  errors="coerce")
df["dst_port"]  = pd.to_numeric(df["dst_port"],  errors="coerce")

# Normalise les timestamps en secondes relatives au début de la capture
t0 = df["timestamp"].min()
df["t_rel"] = df["timestamp"] - t0
df["t_min"] = df["t_rel"] / 60  # en minutes

# -------------------------
# 3️⃣ Graphiques
# -------------------------
sns.set_theme(style="darkgrid", palette="deep")
COLORS = {
    "attacker" : "#e74c3c",
    "dc"       : "#2980b9",
    "internal" : "#f39c12",
    "normal"   : "#95a5a6",
    "rdp"      : "#8e44ad",
}

# ── Graphique 1 : Volume des échanges par paire IP (top 10) ──────────────────
print("📊 Graphique 1 – Volume des échanges par paire IP...")

pair_vol = (
    df.assign(pair=lambda x: x.apply(
        lambda r: " ↔ ".join(sorted([str(r.src_ip), str(r.dst_ip)])), axis=1))
    .groupby("pair")["packet_length"].sum()
    .sort_values(ascending=False)
    .head(10)
    / 1_000_000  # en MB
)

fig, ax = plt.subplots(figsize=(11, 5))
colors_bar = []
for label in pair_vol.index:
    if ATTACKER_IP in label:
        colors_bar.append(COLORS["attacker"])
    elif INTERNAL_SUSPECT in label:
        colors_bar.append(COLORS["internal"])
    else:
        colors_bar.append(COLORS["normal"])

bars = ax.barh(pair_vol.index, pair_vol.values, color=colors_bar, edgecolor="white")
ax.set_xlabel("Volume échangé (MB)", fontsize=12)
ax.set_title("🔴 Top 10 des paires IP par volume — rouge = attaquant, orange = poste suspect",
             fontsize=12, fontweight="bold")
ax.invert_yaxis()
for bar, val in zip(bars, pair_vol.values):
    ax.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height()/2,
            f"{val:.1f} MB", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("graph1_volume_par_paire.png", dpi=150)
plt.show()
print("   → Sauvegardé : graph1_volume_par_paire.png")


# ── Graphique 2 : Brute-force RDP — fréquence des connexions dans le temps ───
print("📊 Graphique 2 – Brute-force RDP dans le temps...")

rdp_bf = df[df["is_rdp_bruteforce"] == 1].copy()

# Fenêtre glissante de 30 secondes
rdp_bf_sorted = rdp_bf.sort_values("t_rel")
rdp_bf_sorted["window"] = (rdp_bf_sorted["t_rel"] // 30).astype(int)
rdp_count = rdp_bf_sorted.groupby("window").size().reset_index(name="count")
rdp_count["t_min"] = rdp_count["window"] * 30 / 60

fig, ax = plt.subplots(figsize=(12, 4))
ax.fill_between(rdp_count["t_min"], rdp_count["count"],
                color=COLORS["attacker"], alpha=0.7)
ax.plot(rdp_count["t_min"], rdp_count["count"],
        color=COLORS["attacker"], linewidth=1.5)
ax.set_xlabel("Temps depuis début de la capture (minutes)", fontsize=11)
ax.set_ylabel("Tentatives RDP / 30 sec", fontsize=11)
ax.set_title(
    f"🔴 Brute-force RDP : {ATTACKER_IP} → {DC_IP}:3389\n"
    f"Pic = maximum de tentatives par fenêtre de 30 secondes",
    fontsize=12, fontweight="bold"
)
ax.axhline(rdp_count["count"].mean(), color="white", linestyle="--",
           linewidth=1, label=f"Moyenne : {rdp_count['count'].mean():.0f} tentatives/30s")
ax.legend()
plt.tight_layout()
plt.savefig("graph2_bruteforce_rdp.png", dpi=150)
plt.show()
print("   → Sauvegardé : graph2_bruteforce_rdp.png")


# ── Graphique 3 : Port source incrémental (signature brute-force) ─────────────
print("📊 Graphique 3 – Incrémentation du port source (signature brute-force)...")

rdp_bf_ports = (rdp_bf_sorted[["t_min", "src_port"]]
                .dropna()
                .head(300))   # 300 premiers paquets pour lisibilité

fig, ax = plt.subplots(figsize=(12, 4))
ax.scatter(rdp_bf_ports["t_min"], rdp_bf_ports["src_port"],
           color=COLORS["attacker"], s=8, alpha=0.6)
ax.set_xlabel("Temps (minutes)", fontsize=11)
ax.set_ylabel("Port source de l'attaquant", fontsize=11)
ax.set_title(
    "🔴 Incrémentation du port source — preuve d'un robot de brute-force\n"
    "(chaque point = une tentative de connexion RDP)",
    fontsize=12, fontweight="bold"
)
plt.tight_layout()
plt.savefig("graph3_port_source_incrementel.png", dpi=150)
plt.show()
print("   → Sauvegardé : graph3_port_source_incrementel.png")


# ── Graphique 4 : Timeline globale des échanges par acteur ───────────────────
print("📊 Graphique 4 – Timeline des échanges par acteur...")

# Résolution : fenêtre de 5 minutes
df["window_5min"] = (df["t_min"] // 5).astype(int)

def label_actor(row):
    if row["src_ip"] == ATTACKER_IP or row["dst_ip"] == ATTACKER_IP:
        return "Attaquant externe"
    elif row["src_ip"] == INTERNAL_SUSPECT or row["dst_ip"] == INTERNAL_SUSPECT:
        return "Poste interne suspect"
    else:
        return "Trafic normal"

df["actor"] = df.apply(label_actor, axis=1)

timeline = (df.groupby(["window_5min", "actor"])["packet_length"]
              .sum().reset_index())
timeline["t_min_label"] = timeline["window_5min"] * 5

actor_colors = {
    "Attaquant externe"    : COLORS["attacker"],
    "Poste interne suspect": COLORS["internal"],
    "Trafic normal"        : COLORS["normal"],
}

fig, ax = plt.subplots(figsize=(14, 5))
for actor, grp in timeline.groupby("actor"):
    ax.plot(grp["t_min_label"], grp["packet_length"] / 1e6,
            label=actor, color=actor_colors[actor],
            linewidth=2 if actor != "Trafic normal" else 1,
            alpha=0.9)

ax.set_xlabel("Temps depuis début de la capture (minutes)", fontsize=11)
ax.set_ylabel("Volume (MB) par fenêtre de 5 min", fontsize=11)
ax.set_title(
    "📈 Timeline des échanges réseau par acteur\n"
    "Rouge = attaquant | Orange = poste interne compromis | Gris = trafic normal",
    fontsize=12, fontweight="bold"
)
ax.legend(fontsize=10)
plt.tight_layout()
plt.savefig("graph4_timeline_acteurs.png", dpi=150)
plt.show()
print("   → Sauvegardé : graph4_timeline_acteurs.png")


# ── Graphique 5 : Répartition des protocoles (attaquant vs reste) ─────────────
print("📊 Graphique 5 – Répartition des protocoles...")

fig, axes = plt.subplots(1, 2, figsize=(11, 5))

for ax, (mask, title) in zip(axes, [
    (df["is_attacker"] == 1, f"Trafic de/vers\nl'attaquant ({ATTACKER_IP})"),
    (df["is_attacker"] == 0, "Reste du trafic\n(réseau interne)"),
]):
    sub = df[mask]
    proto_counts = sub["proto"].value_counts()
    ax.pie(proto_counts, labels=proto_counts.index,
           autopct="%1.1f%%", startangle=90,
           colors=sns.color_palette("Set2", len(proto_counts)))
    ax.set_title(title, fontsize=12, fontweight="bold")

fig.suptitle("🔵 Répartition TCP / UDP / autre selon l'acteur",
             fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("graph5_repartition_protocoles.png", dpi=150)
plt.show()
print("   → Sauvegardé : graph5_repartition_protocoles.png")

print("\n✅ Analyse terminée. 5 graphiques générés.")
