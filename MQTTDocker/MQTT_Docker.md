# Simulation d'un échange MQTT dans un Docker

## Prérequis
- Installation de Docker Desktop
- Installation librairie Python pour la simulation du protocole MQTT : Paho MQTT (`pip install paho-mqtt`)
- Lancer Docker Desktop

Optionnel :
- Installer WireShark

## Configuration TLS (Port 8883) avec EMQX

**EMQX** est un broker MQTT moderne qui supporte nativement le port 8883 avec TLS.

### Générer les certificats TLS
Avant de lancer Docker, générez les certificats auto-signés :

```bash
python generate_certs.py
```

Cela créera les fichiers suivants dans le dossier `certs/`:
- `ca.crt` - Certificat de l'autorité de certification
- `server.crt` - Certificat du serveur EMQX
- `server.key` - Clé privée du serveur EMQX

## Lancement

### Option 1 : Trafic NON CHIFFRÉ (Port 1883)
Pour capturer le trafic MQTT **en clair** sur le port 1883 :

```bash
docker-compose -f docker-compose-unencrypted.yml up --build
```

Cela génère : `capture/mqtt_unencrypted.pcap`

### Option 2 : Trafic CHIFFRÉ (Port 8883 - TLS)
Pour capturer le trafic MQTT **chiffré** avec TLS sur le port 8883 :

**IMPORTANT** : Générez d'abord les certificats :
```bash
python generate_certs.py
```

Puis lancez :
```bash
docker-compose -f docker-compose-encrypted.yml up --build
```

Cela génère : `capture/mqtt_encrypted.pcap`

### Option 3 : Configuration complète (Tous les ports)
Pour lancer avec tous les ports activés (flexibilité avec variables d'environnement) :

```bash
docker-compose up --build

MQTT_PORT=1883 MQTT_TLS=false docker-compose up --build
```

Cela génère : `capture/mqtt_capture.pcap`

## Visualisation des échanges réseau avec WireShark
1. Lancer WireShark
2. Ouvrir le fichier `.pcap` approprié depuis WireShark :
   - **Non chiffré** : `capture/mqtt_unencrypted.pcap` - **Vous verrez les messages en clair !**
   - **Chiffré** : `capture/mqtt_encrypted.pcap` - **Vous verrez du bruit (trafic chiffré)**
3. Comparer les deux captures pour voir la différence

## Différences visibles entre les deux captures

### Trafic non chiffré (Port 1883)
- ✅ Vous voyez **le contenu complet** des messages MQTT
- ✅ Vous voyez les **topics** en clair
- ✅ Les **payloads** sont lisibles
- ✅ Idéal pour apprendre et déboguer

### Trafic chiffré (Port 8883 avec TLS)
- 🔒 Vous voyez uniquement le **TLS Handshake** au début
- 🔒 Les données **échangées** sont chiffrées et **illisibles**
- 🔒 Seul le **TCP** et **TLS** sont visibles
- 🔒 Idéal pour la production et la sécurité

## Architecture

### Services
- **emqx**: Broker MQTT moderne écoutant sur:
  - Port 1883 (MQTT classique, non chiffré)
  - Port 8883 (MQTT over TLS, chiffré)
  - Port 8083 (MQTT over WebSocket)
  - Port 8084 (MQTT over WebSocket TLS)
  - Port 18083 (Interface web d'administration)
- **publisher**: Client qui publie des messages toutes les 5 secondes
- **subscriber**: Client qui s'abonne et affiche les messages reçus
- **tcpdump**: Capture le trafic réseau et l'enregistre dans `capture/`

### Ports exposés
- `1883:1883` - MQTT standard (non chiffré)
- `8883:8883` - MQTT over TLS (chiffré)
- `8083:8083` - WebSocket MQTT
- `8084:8084` - WebSocket MQTT TLS
- `18083:18083` - Interface web EMQX

## Avantages d'EMQX vs Mosquitto
- ✅ Support natif du port 8883 avec TLS
- ✅ Interface web d'administration (http://localhost:18083)
- ✅ Meilleure scalabilité
- ✅ Plus de fonctionnalités (authentification, monitoring, etc.)
- ✅ Configuration plus simple pour TLS

## Configuration personnalisée

Les scripts `publisher.py` et `subscriber.py` supportent maintenant les variables d'environnement :

| Variable | Défaut | Description |
|----------|--------|-------------|
| `MQTT_BROKER` | `mosquitto` | Adresse du broker MQTT |
| `MQTT_PORT` | `8883` | Port du broker |
| `MQTT_TLS` | `true` | Activer TLS/SSL (`true`/`false`) |
| `MQTT_CERT_PATH` | `/opt/certs/ca.crt` | Chemin vers le certificat CA |

Exemple personnalisé :
```bash
MQTT_PORT=1883 MQTT_TLS=false docker-compose up --build
```

## Ressources
- MQTT sur WireShark : https://www.emqx.com/en/blog/mastering-mqtt-analysis-with-wireshark
- EMQX Documentation : https://www.emqx.io/docs
- Paho MQTT Python: https://github.com/eclipse/paho.mqtt.python

