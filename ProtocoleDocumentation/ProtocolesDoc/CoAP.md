![LogoCoAP][0]

---

# Protocole [CoAP][1]


## Histoire 

Le protocole CoAP (ou Protocole d'application contraint) est créé par le groupe CoRE (Constrained Restful Environment).

**Objectif** : Protocole destiné pour fonctionner avec l'IoT.

- Conception et standardisation du protocole en 2010
- Spécification du protocole CoAP en 2014

CoAP est utilisé dans :
- La santé : les dispositifs médicaux, données en temps réel
- La domotique : contrôle de thermostats au serrures intelligentes
- Les systèmes de surveillance environnementaux : mesure de température, humidité ou qualité de l'air

---

## Caractéristiques du protocole

Présent dans l'internet des objets, CoAP est un protocole requête/réponse basé sur l'architecture REST (client/serveur comme HTTP).
Fonctionne sur l'IPv6 connu sous le nom de 6LowPAN
Il est cependant différent de HTTP car HTTP est un protocole trop lourd, qui demande un encodage/décodage et énormément de bande passante.
Il utilise les datagrammes UDP pour échanger les messages car UDP a de meilleures performances que TCP

CoAP possède deux sous-couches :

![Image_sous_couches][2]

La sous-couche *Message* gère la qualité de service avec 4 types de messages différents :
- type CON (Confirmable Message) : Le message est transmis jusqu'à la confirmation de réception ou d'un timeout
- type ACK (Acknowledgement Message) : Le message qui confirme la réception d'un messgage CON
- type NON (Non-confirmable Message) : Le message est envoyé sans confirmation
- type RST (Reset Message) : le message signale une erreur de traitement d’un message reçu de type CON ou NON.

![Image_echange_CONACK][4]

La sous-couche *Request/Response* gère les messages et va utiliser 4 méthodes :
- Méthode GET
- Méthode POST
- Méthode PUT
- Méthode DELETE

Ajout récent des méthodes FETCH et PATCH de HTTP à CoAP

Deux réponses sont possibles pour un serveur :
- Piggybacked : envoi la valeur dans l'ACK
- Separate : envoi un ACK vide puis renvoi un CON avec la valeur attendue plus tard

Un *Token* est utilisé pour confirmer qu'un ACK correspond à un CON reçu

Format d'un datagramme CoAP :

![Image_Format_CoAP][3]

La légèreté de CoAP provient de l'en-tête allant de 4 (taille de base) à 12 octets (taille du token qui peut être nulle)

#### Avantages

- Fonctionne sans connexion établie au préalable avec le serveur
- Conception légère qui utilise très peu de bande passante

#### Inconvénients

- Pas totalement fiable malgré la méthode de confirmation des messages
- Peut poser problèmes avec la traduction d'adresses réseau (NAT) et les pare-feu
  
---

## Fonctionnement

CoAP fonctionne sur un système client/serveur basé sur UDP

- Un client va envoyer un message CON via un requête GET pour demander une ressource (une température par exemple)
- Tant que le client n'a pas reçu le message ACK, il renvoie la requête après un certain délai.
- Quand le serveur reçoit la requête, soit il envoie directement la ressource dans l'ACK (Piggybacked), soit il envoie d'abord un ACK de confirmation et envoie plus tard un message CON avec la ressource demandé (Separate Response)

---

# Aspect Sécurité

## Problème

CoAP n'est pas sécurisé par défaut.

- Étant basé sur UDP, l'adresse IP source n'est pas vérifiée et donc un attaquant peut donc usurper l'adresse d'un client et réaliser une attaque DDOS en envoyant des requêtes au serveur qui va répondre par plusieurs grosses requêtes au client dont le réseau va saturer.
- Une attaque Man In The Middle est possible dans l'absence de chiffrement des données puisque les méthodes GET et POST circulent en clair.

## Solution

La sécurisation des transmissions se fait via DTLS (utilisation du port 5684 au lieu de 5683 par défaut) qui permet de chiffrer les données, de vérifier l'identité du serveur (parfois du client) et l'intégrité du message

# Ressources

Site de CoAP: https://coap.space/
Wikipédia CoAP : https://fr.wikipedia.org/wiki/CoAP
Informations générales : https://www.ai-futureschool.com/fr/programmation/comprendre-le-protocole-coap.php
Avantages : https://www.dicofr.com/coap-un-protocole-web-essentiel-pour-les-appareils-contraints-de-linternet-des-objets/
Couches et sous-couches : https://odli.isc.heia-fr.ch/lecture/com/coap/#la-sous-couche-message
Vidéo explicative : https://www.youtube.com/watch?v=-mG_HjAPji0&t=27s
Inconvénients CoAP : https://medium.com/@alfreddagenais/websocket-vs-mqtt-vs-coap-quel-est-le-meilleur-protocole-f6114e51a1c7
Sécurisation : https://development.pycom.io/firmwareapi/pycom/network/coap/

<!-- LIENS -->
[0]: https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fres.cloudinary.com%2Frspoc%2Fimage%2Fupload%2Ff_auto%2Fq_auto%2Fv1670840388%2FRS%2520CONTENTFUL%2FDiscovery%2FFR%2FConception%2Fprotocole-communication-iot%2Flogo-coap.png&f=1&nofb=1&ipt=913ef891defe91610bed0f017a5d3b109716079ce918869ccdb97cfb72e5ef81
[1]: https://fr.wikipedia.org/wiki/CoAP
[2]: https://odli.isc.heia-fr.ch/lecture/com/img/coap_layers.drawio.svg
[3]: https://odli.isc.heia-fr.ch/lecture/com/img/coap_message_format.drawio.svg
[4]: https://odli.isc.heia-fr.ch/lecture/com/img/coap_message_retrans.drawio.svg