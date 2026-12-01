![LogoXMPP][0]

---

# Protocole [XMPP][1]


## Histoire 

![LogoJabber][2]

Inspiré de ICQ, c'est en 1998 que Jeremie Miller invente Jabber, un protocole de messagerie instantané utilisant le XML.
**Objectif** : Créer un protocole de messagerie instantané et décentraliser l'échange de données
En janvier 1999, il sort une plateforme open source pour la messagerie instantanée.
En août 1999, appel à la standardisation du protocole par l'IETF mais sans issue.
Le protocole était conçu, ainsi qu’un serveur fonctionnel (jabberd) et des clients de test (WinJab et Gabber). 

Version 1.0 du serveur jabberd en mai 2000
Version 1.2 du serveur empêche l'usurpation d'identités de serveur

Jabber Software Foundation créée en 2001
Reconnaissance du protocole par l'IETF en 2002
La fondation devient XSF (XMPP Standards Foundation) en 2007 et propose des services dce TLS/SSL


Le protocole est adopté par les acteurs d'internet :
- Apple (2005)
- Google (2005 à 2013)
- Facebook (2008 à 2013)
- Skype en 2011
- Whatsapp (aujourd'hui)

---

## Caractéristiques du protocole


Présent dans l'internet des objets, XMPP (Protocole Extensible de Présence et de Messagerie) est un ensemble de protocoles qui permet de réaliser de la messagerie en temps réel. 
XMPP est fondé sur une ar­chi­tec­ture client-serveur décentralisée et le standard ouvert XML.

Les messages vont passer par différents serveurs avant d'arriver à leur destinataire. 
Les serveurs par lesquels transitent ces informations peuvent être privés (intranet) ou publics via internet.
L'ensemble de ces serveurs vont former le **réseau Jabber**.
Un utilisateur va posséder un nom d'utilisateur **Jabber ID** : "@nom"
Et va avoir une adresse associée à son serveur : "nom@domain.com"

Les ports utilisés sont :
- Port 5222 : pour une communication client-serveur (Flux TCP chiffré TLS)
- Port 5223 : pour une communication client-serveur (Flux TCP chiffré SSL)
- Port 5269 : pour une communication serveur-serveur (Flux TCP chiffré TLS)

XMPP intègre un mécanisme de Publisher/Subscriber

#### Avantages

- Protocoles et documents officiels libres
- Normalisé par l'IETF
- Décentralisé, utilise plusieurs points d'accès (pas de serveur central)
- Possible de créer des extensions


#### Inconvénients

- **/!\ Xmpp n'est pas sécurisé nativement. Possibilité de le sécuriser avec un chiffrement**
- Interopérabilité limitée entre les différentes implémentations
- Le XML peut être assez coûteux
- Plus compliqué à développer que MQTT ou CoAP

---

## Fonctionnement

![SchemaFonctionnement][3]
---

# Aspect Sécurité

## Problème

Le protocole XMPP n'est pas sécurisé par défaut

Comme vu dans les inconvénients, XMPP n'est pas sécurisé nativement.
Il est donc possible qu'un attaquant réalise une attaque Man In The Middle en interceptant les messages et données transmises via les serveurs.
Cela pose un réel problème, car il peut donc lire les messages envoyés entre deux utilisateurs.

## Solution (Partie très peu documentée)

Plusieurs solutions de sécurisation existent :

**Les chiffrements :**
- Le chiffrement OMEMO
- Le chiffrement OpenPGP

**Les protocoles :**
- Protocole OTR
- Protocole S/MIME
- Protocole ZRTP


# Ressources

Site de XMPP : https://xmpp.org/
Wikipédia XMPP : https://fr.wikipedia.org/wiki/Extensible_Messaging_and_Presence_Protocol
Informations générales : https://www.ionos.fr/digitalguide/serveur/know-how/xmpp/
Vidéo explicative de protocole XMPP : https://www.youtube.com/watch?v=GurbaZzwYvU
Sécurisation : https://next.ink/23563/87671-la-fondation-xmpp-donne-signal-dun-chiffrement-generalise-echanges/

<!-- LIENS -->
[0]: https://upload.wikimedia.org/wikipedia/commons/thumb/9/95/XMPP_logo.svg/langfr-250px-XMPP_logo.svg.png 
[1]: https://fr.wikipedia.org/wiki/Extensible_Messaging_and_Presence_Protocol
[2]: https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Jabber_logo.svg/250px-Jabber_logo.svg.png
[3]: http://www.frugalprototype.com/wp-content/uploads/2015/12/xmppschema.png