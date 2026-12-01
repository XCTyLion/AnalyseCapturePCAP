![LogoAMQP][0]

---

# Protocole [AMQP][1]


## Histoire 

Le protocole AMQP est un protocole libre open source développé par la banque JPMorgan Chase. 

**Objectif** : Standardiser les échanges entre les serveurs de messages

- Lancé par John O'Hara chez JPMorgan Chase en 2003 (Londres)
- De mi-2004 à mi-2006, JPMorgan Chase pilote la conception du protocole et mandate la société IMatrix afin de développer un broker en C et de rédiger la documentation
- Standardisation en 2005 par un groupe de travail crée par JPM Chase réunissant Cisco Systems, IONA Technologies, Red Hat, TWIST et IMatrix
- Publication de AMQP 1.0 en octobre 2011
- Norme adoptée par l'ISO et la CEI en avril 2014 (ISO/IEC 19464)

AMQP est principalement utilisé dans le secteur financier pour transmettre des messages au client d'une banque

---

## Caractéristiques du protocole

AMQP (Advanced Message Queuing Protocol) présent dans la sphère de l'IoT, est basé sur le TCP/IP pour l'échange entre les clients et le broker.

**/!\ Ici nous allons nous intéressé à la version AMQP 0-9-1 qui est le standard de l'industrie grâce à RabbitMQ.** La version 1.0 a modifié cette architecture

AMQP fonctionne sur un système *broker*/*publisher*/*subscriber* similaire à MQTT
Dans ce protocole, on va avoir un type serveur et deux types de client :
- Le Broker
- Les Publishers
- Les Consumers

Dans AMQP, le broker va contenir :
- Un *Exchange*
- Des *Queues*

L'Exchange va orienter les messages selon 4 catégories distinctes de zones de correspondance :
- Directe : Les messages sont orientés selon une clé d'orientation précise
- Thématique : Les messages sont orientés en fonction du modèle de la clé d'orientation
- Éventail : Les messages sont envoyés à toutes les files d'attente connectées à la zone de correspondance
- En-têtes : Les messages sont dirigés en fonction des en-têtes de message et non de la clé d'orientation
Si le message est envoyé sans files d'attente clé ou aucune clé de liaison correspondant à la clé de routage, le message est considéré comme perdu

Pour relier un Exchange à une file d'attente, on utilise un *Binding* (une liaison). C'est ce Binding qui contient la clé de routage utilisée par l'Exchange pour savoir où envoyer le message.

Les files d'attente sont associées à plusieurs zones de correspondance. Elles vont garder les messages jusqu'à leur envoi aux Consumers

Autres caractéristiques du protocole

- Protocole unidirectionnel
- Implémenté majoritairement avec RabbitMQ
- Messages en deux parties : en-tête/contenu

#### Avantages

- Transmission fiable avec plusieurs qualités de services
- Stockage des messages dans une file d'attente (persistantes ou temporaires)
- Permet une communication asynchrone
- Interopérabilité : il n'est pas utilisé uniquement dans l'IoT, mais dans plusieurs domaines
- Communication peer-to-peer possible
- Open Source permet de pouvoir s'approprier le protocole et une utilisation à travers plusieurs langages de programmation

#### Inconvénients

- Rétrocompatibilité impossible avec les anciennes versions
- Demande plus de bande passante que MQTT ou CoAP
- Plus complexe et plus vaste que MQTT ou CoAP
  
---

## Fonctionnement

Le broker va agir comme un observeur qui va relayer les messages entre les Publishers et les Consumers :
- Les Publishers vont envoyer les messages à l'Exchange
- L'Exchange du broker va envoyer les messages vers les files d'attente associées
- Les files d'attente vont envoyer les messages aux Consumers associés
- Les Consumers vont traiter la ressource demandée
- Les files d'attente vont supprimer les messages distribués


![Fonctionnement_AMQP][2]

---

# Aspect Sécurité

## Problème

Par défaut, le protocole AMQP n'est pas sécurisé. Il utilise le port TCP **5672** où les données sont transmises en clair.
Un attaquant pourrait intervenir :
- **Man In The Middle (MITM)** : un attaquant pourrait écouter sur le réseau et lire les messages envoyés
- **Usurpation d'identité** : S'il n'y a pas d'authentification, l'attaquant peut se faire passer pour un publisher et envoyer de fausses informations ou usurper un consumer pour voler des informations

## Solution

Deux possibilités de sécuriser le protocole :
- Chiffrement TLS/SSL : On utilise le protocole **AMQPS** (port 5671) qui permet de chiffrer via TLS le canal TCP.
- Authentification SASL : AMQP intègre nativement le SASL (Simple Authentication and Security Layer) qui permet au broker d'exiger une authentification.

# Ressources

Site de AMQP: https://www.amqp.org/
Wikipédia AMQP : https://fr.wikipedia.org/wiki/Advanced_Message_Queuing_Protocol
Informations générales/Avantages : https://www.ionos.fr/digitalguide/sites-internet/developpement-web/advanced-message-queuing-protocol-amqp/
Fonctionnement : https://lab.wallarm.com/what/protocole-de-mise-en-file-dattente-de-messages-avance-amqp/?lang=fr
Avantages/Inconvénients : https://www.rfwireless-world.com/terminology/amqp-protocol-advantages-disadvantages


<!-- LIENS -->
[0]: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTno9J_1PjvUOD1S8ZdpNrRHGN2DiKZx3UzQw&s
[1]: https://fr.wikipedia.org/wiki/Advanced_Message_Queuing_Protocol
[2]: https://i0.wp.com/lab.wallarm.com/wp-content/uploads/2024/12/166.2-min-2.jpg?w=770&ssl=1