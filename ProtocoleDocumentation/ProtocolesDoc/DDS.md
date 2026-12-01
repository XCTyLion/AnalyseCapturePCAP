![LogoDDS][0]

---

# Standard [DDS][1]


## Histoire 

La spécification du standard DDS démarre en 2001
L'OMG (Object Management Group) publie la version 1.0
Plusieurs versions arrivent par la suite :
- Version 1.0 en 2001
- Version 1.1 en Décembre 2005
- Version 1.2 en Janvier 2007
- Version 1.4 en Avril 2015

Pour la version 2.0 du standard :
- Version 2.0 en Avril 2008
- Version 2.1 en Novembre 2010
- Version 2.2 en Septembre 2014
- Version 2.3 en Mai 2019

**Objectif** : Créer une technologie évoluée d'échange de données typées, classifiées par sujet via un réseau

DDS est utilisé dans :
- L'aéronautique
- La robotique
- L'automobile autonome
- L'IoT Industriel

Par des entreprises comme :
- La NASA
- Volkswagen
- Bosch
- CoFlight

---

## Caractéristiques du protocole

Présent dans l'internet des objets, DDS est un standard middleware de réseau qui fonctionne sur un principe de *Publisher*/*Subscriber*

Contrairement à MQTT et à CoAP, DDS utilise une architecture sans courtier que l'on appelle *brokerless*

Dans ce standard, on va posséder deux types de client :
- Les Publishers
- Les Subscribers

Une application peut agir en tant que Publishers, Subscribers ou les deux

DDS prend en charge 23 Quality of Service (QoS) qui permet de définir différents critères comme la fiabilité, la priorité ou encore l'urgence des messages.

DDS transmet les messages via le protocole RTPS (Real-Time Publish-Subscribe) qui transmet sur le réseau. Il fonctionne sur UDP et assure la découverte automatique des participants (plug-and-play)

#### Avantages

- S'adapte aux besoins et permet de gérer un grand nombre de valeurs
- Nombreuses politiques QoS (Quality of Service)
- Échange rapide des données
- Interopérabilité : Logiciel et open source, bibliothèques C, C++, Java, Python, etc...
- Aucun courtier
- Fonction *plug-and-play*

#### Inconvénients

- Grosse consommation de bande passante
- Publications assez lourdes
- Plus complexe à mettre en œuvre que MQTT ou CoAP

---

## Fonctionnement

![Fonctionnement DDS][2]

Les deux clients communiquent entre eux au sein d'un Global Data Space (espace de données global) :
- Les Publishers publient sur des Topics
- DDS identifie les Subscribers abonnés à ce Topic
- La publication est transmise au Subscriber

---

# Aspect **Sécurité**

## Problème

Le protocole DDS n'est pas sécurisé nativement. L'architecture sans courtier rend la sécurisation plus difficile au niveau des accès
Il est possible de réaliser plusieurs attaques différentes comme :
- Une attaque Man In The Middle [MITM] : interception des échanges entre les Publishers et les Subscribers
- Usurpation d'identité : puisqu'il n'y a pas d'authentification, un attaquant pourrait se faire passer pour un Publisher et envoyer des informations fausses ou de se faire passer pour un Subscriber et voler des données
- Attaque DoS : Un attaquant peut submerger le réseau en envoyant plusieurs publications pour faire saturer les Subscribers

## Solution

L'OMG a publié la spécification DDS Security qui définit une architecture sécurisée basée sur des plugins qui assurent la sécurité :
- Authentication Plugin : contrôle les identités entre les participants
- Access Control Plugin : contrôle les autorisations des participants
- Cryptographic Plugin : chiffre les données

# Ressources

Site de DDS : (https://www.dds-foundation.org/what-is-dds-3/)
Wikipédia DDS FR : https://fr.wikipedia.org/wiki/Data_Distribution_Service
Wikipédia DDS EN : https://en.wikipedia.org/wiki/Data_Distribution_Service
Avantages/Inconvénients : https://www.rfwireless-world.com/terminology/dds-protocol-advantages-disadvantages
Sécurisation : https://publikationen.bibliothek.kit.edu/1000176707/161865671

<!-- LIENS -->
[0]: https://pavelpohanka.cz/wp-content/uploads/2015/01/OMG_DDS.png
[1]: https://fr.wikipedia.org/wiki/Data_Distribution_Service
[2]: https://www.rfwireless-world.com/.netlify/images?url=_astro%2FDDS-protocol-architecture.CGyNnHGv.jpg&w=557&h=345&dpl=6a084632ba53fc286d2e0ed2