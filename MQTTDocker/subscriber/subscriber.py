from datetime import datetime
import paho.mqtt.client as mqtt
import os
import socket
import time

# Configuration du broker
BROKER_HOST = os.getenv("MQTT_BROKER", "mosquitto")
BROKER_PORT = int(os.getenv("MQTT_PORT", "1883"))
USE_TLS = os.getenv("MQTT_TLS", "false").lower() == "true"
CERT_PATH = os.getenv("MQTT_CERT_PATH", "/opt/certs/ca.crt")

def on_message(client, userdata, msg):
    print(f"[{datetime.now()}] Reçu : {msg.topic} -> {msg.payload.decode()}", flush=True)


def wait_for_broker(host: str, port: int, timeout: int = 60, interval: int = 2):
    start = time.time()
    while True:
        try:
            with socket.create_connection((host, port), timeout=5):
                return
        except OSError:
            elapsed = time.time() - start
            if elapsed >= timeout:
                raise RuntimeError(f"Impossible de joindre {host}:{port} après {timeout}s")
            print(f"[{datetime.now()}] Broker non disponible sur {host}:{port}, nouvelle tentative dans {interval}s...", flush=True)
            time.sleep(interval)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.reconnect_delay_set(min_delay=1, max_delay=10)

# Configurer TLS si nécessaire
if USE_TLS:
    print(f"[TLS] Activation de TLS/SSL avec le certificat: {CERT_PATH}", flush=True)
    client.tls_set(CERT_PATH)
    client.tls_insecure = True  # Pour les certificats auto-signés

print(f"[{datetime.now()}] Tentative de connexion à {BROKER_HOST}:{BROKER_PORT}...", flush=True)
wait_for_broker(BROKER_HOST, BROKER_PORT)
client.connect(BROKER_HOST, BROKER_PORT, 60)
print(f"[{datetime.now()}] Connecté ! En attente de messages...", flush=True)
client.subscribe("test/topic")
client.on_message = on_message

client.loop_forever()
