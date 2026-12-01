![LogoMQTT][0]

---

# Protocole [MQTT][1]


## Histoire 
Andy Stanford-Clark et Arlen Nipper créent la première version du protocole en 1999
Les deux développeurs souhaitaient superviser un oléoduc au milieu du désert en passant par des satellites
Une connexion satellite à l'époque était très coûteuse
**Objectif** : Un protocole efficace en bande passante, léger et peu coûteux en énergie

Standardisation du protocole en 2013 par l'organisation [OASIS][2] en 2013.
Le protocole devient un outil clé dans le domaine de l'IoT car MQTT est simple, évolutif et fonctionne sur des réseaux de faible puissance

- Version MQTT 3.1 en 2010 par IBM
- MQTT 3.1.1 standard d'OASIS en 2014
- Version MQTT 5 en 2019

Aujourd'hui MQTT est énormément utilisé dans la domotique, la robotique, l'automobile ou encore la télécommunication

---

## Caractéristiques du protocole

Présent dans l'internet des objets, MQTT (Message Queuning Telemetry Transport) est un protocole basé sur le TCP/IP pour l'échange entre le Broker et les clients

MQTT fonctionne sur un principe de *Broker*/*Publisher*/*Subscriber*
Dans ce protocole, on va avoir un type serveur et deux types de client :
- Le Broker (le courtier en français)
- Les Publishers
- Les Subscribers

Autres caractéristiques du protocole :

- Port par défaut : TCP 1883 (non chiffré)
- Publication de messages par les clients à un topic
- Abonnement des clients à un topic
- Assure un maintien des connexions entre le Broker et les clients
- Déconnexion possible de la part des clients

MQTT implémente le mécanisme LWT (Last Will and Testament). Cela permet aux clients de laisser un message "testament" que le Broker diffusera aux autres abonnés en cas de déconnexion accidentelle ou imprévue.

#### Avantages

- Léger : MQTT minimise la taille des paquets avec une en-tête allant de 2 à 5 octets
- Communication possible dans des zones à faible bande passante
- Compatibilité avec de nombreux appareils
- Informations en temps réel
- Fiabilité avec plusieurs niveaux de qualité de service :
  - **QoS 0** : Envoi sans attente d'ACK
  - **QoS 1** : Envoi mais attend un ACK (Peut recevoir des publications en double)
  - **QoS 2** : Envoi, attend un ACK sans duplication de publication

#### Inconvénients
- **/!\ MQTT n'est pas sécurisé nativement.** Possibilité de le sécuriser avec SSL/TLS.
- Plus lent par rapport à d'autres protocoles comme CoAP
- Moins sophistiqué par rapport au protocole AMQP
  
---

## Fonctionnement

Le Broker va agir comme un observeur qui va relayer les messages entre les Publishers et les Subscribers.
Les Publishers vont lui envoyer des publications avec un "*Topic*"
Les subsribers vont s'abonner à un topic en particulier
Quand, le Broker reçoit une publication qui contient un topic et un message, il va envoyer le message de la publication à tous les Subscribers abonnés à ce topic.
Cela permet une répartition des informations de manière centralisée par le Broker.

Aucune base de données n'est présente dans le Broker.
Il fonctionne avec une file d'attente :
- Il reçoit une publication
- La met dans la file d'attente
- Regarde le topic et les Subscribers abonnés à ce topic
- Transmet le message présent dans la publication
- Supprime la publication de la file d'attente
/!\ MQTT possède une fonctionnalité **Retained Message** qui stocke le dernier message. En cas de nouveau Subscriber, le Broker peut envoyer la dernière publication.

![MQTT_Exchange](./MQTT_Exchange.jpg)

---

# Aspect Sécurité

## Problème

Comme vu dans les inconvénients, MQTT n'est pas sécurisé nativement. (port 1883)
Il est donc possible qu'un attaquant réalise une attaque [Man In The Middle (MITM)][4] en interceptant les publications, entre le Publisher et le Broker ou entre le Broker et le Subscriber, dans le but de changer les messages des publications et avoir un contrôle sur les données échangées.
Cela pose un réel problème par exemple dans l'utilisation en domotique, un attaquant qui peut contrôler les messages des publications, peut donc contrôler les actions sur les appareils qu'une personne utilise dans son domicile.

## Solution

#### Sécurisation du Broker

Plusieurs solutions sont possibles afin de sécuriser le Broker :

- Utilisation du port 8883 qui n'accepte que les communications chiffrées. Le Broker doit avoir accès à un certificat, une clé privée valide et une suite cryptographique sécurisée comme TLS ou SSL.
- Possibilité de mettre en place une authentification des clients avec des identifiants/mots de passe/certificat client

#### Sécurisation des clients
- Utilisation du port 8883, posséder un certificat et une clé privée valide
- Possibilité de mettre en place une authentification du Broker
- Possibilité de directement chiffrer le message de la publication

# Ressources

Site de MQTT : https://mqtt.org/ 
Wikipédia MQTT : https://fr.wikipedia.org/wiki/MQTT
Informations générales : https://pandorafms.com/fr/it-topics/quest-ce-que-mqtt/
Vidéo explicative de protocole MQTT : https://youtu.be/w2oDUXlSsKE
Avantages/Inconvénients : https://data-analytics-pour-tous.fr/actu/quels-sont-les-avantages-et-les-inconvenients-de-lutilisation-du-protocole-mqtt-pour-les-reseaux-iot.php
Sécurisation : https://www.riskinsight-wavestone.com/2025/10/la-securite-du-protocole-mqtt/

<!-- LIENS -->
[0]: https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fparspack.com%2Fblog%2Fwp-content%2Fuploads%2F2025%2F03%2Fwhat-is-MQTT.png&f=1&nofb=1&ipt=c11a7421d64027bceb12d9cb646db62d14537f379ff31a4e9c3377ddec289b3b
[1]: https://fr.wikipedia.org/wiki/MQTT
[2]: https://fr.wikipedia.org/wiki/Organization_for_the_Advancement_of_Structured_Information_Standards
[3]: ./Broker.jpg
[4]: https://fr.wikipedia.org/wiki/Attaque_de_l%27homme_du_milieu