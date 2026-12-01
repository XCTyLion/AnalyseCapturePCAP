# Guide rapide : Comparaison MQTT chiffré vs non-chiffré

## 🎯 Objectif
Comparer le trafic MQTT sur le port **1883 (non chiffré)** et le port **8883 (chiffré avec TLS)** pour voir la différence dans Wireshark.

---

## 📋 Étapes

### Étape 1 : Générer les certificats (une seule fois)
```bash
python generate_certs.py
```
✅ Cela crée `certs/ca.crt`, `certs/server.crt`, `certs/server.key`

---

### Étape 2A : Capturer le trafic NON CHIFFRÉ (Port 1883)

```bash
docker-compose -f docker-compose-unencrypted.yml up --build
```

Attendez que les messages soient publiés (~30 secondes), puis appuyez sur `Ctrl+C`

**Résultat** : `capture/mqtt_unencrypted.pcap`

---

### Étape 2B : Capturer le trafic CHIFFRÉ (Port 8883)

```bash
docker-compose -f docker-compose-encrypted.yml up --build
```

Attendez que les messages soient publiés (~30 secondes), puis appuyez sur `Ctrl+C`

**Résultat** : `capture/mqtt_encrypted.pcap`

---

### Étape 3 : Comparer les captures dans Wireshark

1. Ouvrez **Wireshark**
2. Fichier → Ouvrir → `capture/mqtt_unencrypted.pcap`
3. **Observez** :
   - ✅ Les messages MQTT en **clair**
   - ✅ Les **topics** lisibles
   - ✅ Les **payloads** visibles
   - Filtrez avec : `mqtt`

4. Puis ouvrez `capture/mqtt_encrypted.pcap`
5. **Observez** :
   - 🔒 Le **TLS Handshake** au début
   - 🔒 Les données **illisibles** (chiffrées)
   - Filtrez avec : `tls or ssl`

---

## 📊 Différences clés

| Aspect | Port 1883 (Non chiffré) | Port 8883 (Chiffré) |
|--------|----------------------|-----------------|
| **Lisibilité** | ✅ Contenu visible | 🔒 Contenu chiffré |
| **Topics** | ✅ Lisibles | 🔒 Cachés |
| **Payloads** | ✅ Lisibles | 🔒 Cachés |
| **Sécurité** | ❌ Aucune | ✅ TLS/SSL |
| **Performance** | ⚡ Plus rapide | ⚡ Légèrement plus lent |

---

## 🧹 Nettoyer les containers
```bash
docker-compose -f docker-compose-unencrypted.yml down -v
docker-compose -f docker-compose-encrypted.yml down -v
docker-compose down -v
```

---

## 💡 Conseils

1. **Nettoyez avant chaque test** : Les noms de containers sont figés, donc supprimez les anciens avant de relancer
2. **Attendez la capture** : Laissez au moins 1-2 cycles de publication (5-10 secondes)
3. **Filtrez dans Wireshark** :
   - Non chiffré : `mqtt` pour voir les protocoles
   - Chiffré : `tls` ou `ssl` pour voir la négociation

---

## 🔧 Configuration personnalisée

Vous pouvez aussi modifier directement `docker-compose.yml` et utiliser des variables d'environnement :

```bash
# Non chiffré
MQTT_PORT=1883 MQTT_TLS=false docker-compose up --build

# Chiffré (défaut)
docker-compose up --build
```

Voir `MQTT_Docker.md` pour plus de détails.
