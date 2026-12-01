"""
But du programme :

Ce script a pour objectif de démontrer comment utiliser des techniques de 
Machine Learning pour analyser le trafic réseau et détecter les paquets 
MQTT dans un contexte IoT. MQTT est un protocole léger très utilisé pour 
les objets connectés (IoT), mais il peut être ciblé par des attaques 
telles que flooding, brute-force ou DoS. 

Dans ce projet, nous effectuons les étapes suivantes :

 Chargement du dataset CSV :
   - Le dataset est généré à partir d'un fichier PCAP capturé depuis un 
     réseau IoT.
   - Les colonnes incluent les adresses IP, ports, taille des paquets, 
     indicateur MQTT, taille de la charge utile, et longueur du topic.

 Préparation des features :
   - Sélection des colonnes numériques qui serviront à entraîner le modèle.
   - Ici, nous utilisons : src_port, dst_port, packet_length, payload_size, topic_len.

 Séparation train/test :
   - On sépare le dataset en un ensemble d'entraînement et un ensemble de test.
   - Permet d'évaluer les performances du modèle sur des données non vues.

 Entraînement du modèle :
   - Utilisation d'un RandomForestClassifier (forêts aléatoires) pour prédire
     si un paquet est MQTT ou non.

 Évaluation du modèle :
   - Calcul de l'accuracy (précision globale).
   - Affichage de la matrice de confusion et du rapport de classification.
   - Attention : avec un dataset trop petit ou une seule classe, les métriques
     peuvent être artificiellement parfaites.

Objectif pédagogique :
   - Montrer le flux complet d'un projet ML appliqué à la cybersécurité IoT.
   - Mettre en pratique le pré-traitement de données, l'entraînement et 
     l'évaluation d'un modèle.
   - Identifier les limites d'un petit dataset et comprendre l'importance 
     d'un dataset équilibré (MQTT / non-MQTT).

Remarque :
   - Pour un vrai détecteur d'attaques, il faudra enrichir le dataset avec
     plus de paquets, ajouter des features comme packet_rate, flow_duration,
     payload patterns, et inclure des paquets normaux et malveillants.
==========================================================================
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# -------------------------
# 1️⃣ Charger le dataset
# -------------------------
data = pd.read_csv("mqtt_dataset.csv", sep=";")

print("Colonnes du dataset :", data.columns)
print(data.head())
print(data.info())

# -------------------------
# 2️⃣ Préparer les features
# -------------------------
# Utiliser uniquement les colonnes existantes pour éviter les KeyError
features = ["src_port", "dst_port", "packet_length", "payload_size", "topic_len"]
X = data[features]

# Label
y = data["is_mqtt"]

# -------------------------
# 3️⃣ Séparer train/test
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# -------------------------
# 4️⃣ Créer et entraîner le modèle
# -------------------------
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("Modèle entraîné ✅")

# -------------------------
# 5️⃣ Tester le modèle
# -------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy :", accuracy)

print("Matrice de confusion :")
print(confusion_matrix(y_test, y_pred))

print("Rapport de classification :")
print(classification_report(y_test, y_pred))

# -------------------------
# 6️⃣ Conclusion
# -------------------------
# Ce script fonctionne avec ton CSV actuel et permet de tester un modèle ML
# pour détecter les paquets MQTT. Pour un vrai projet IDS, il faudra :
# - Ajouter des paquets non-MQTT (classe 0)
# - Ajouter des features avancées comme packet_rate et flow_duration
# - Augmenter la taille du dataset pour un apprentissage réaliste
