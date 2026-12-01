
#!/bin/bash

echo "Options :"
echo "1. Capture trafic NON CHIFFRÉ (port 1883)"
echo "2. Capture trafic CHIFFRÉ (port 8883)"
echo "3. Nettoyer les containers"
echo "4. Quitter"
echo ""

while true;
do
  read -p "Choisissez une option (1-4) : " choice
  case $choice in
    1)
      echo "Lancement capture trafic NON CHIFFRÉ..."
      docker-compose -f docker-compose-unencrypted.yml up --build
      echo "Capture sauvegardée : capture/mqtt_unencrypted.pcap"
      ;;
    2)
      echo "Vérification des certificats..."
      if [ ! -f "certs/ca.crt" ]; then
        echo "Certificats manquants. Génération..."
        python generate_certs.py
      fi
      echo "Lancement capture trafic CHIFFRÉ..."
      docker-compose -f docker-compose-encrypted.yml up --build
      echo "Capture sauvegardée : capture/mqtt_encrypted.pcap"
      ;;
    3)
      echo "Nettoyage des containers..."
      docker-compose -f docker-compose-unencrypted.yml down -v
      docker-compose -f docker-compose-encrypted.yml down -v
      docker-compose down -v
      if [ $? -eq 0 ]; then 
        echo "Nettoyage terminé"
      else 
        echo "Erreur lors du nettoyage. Avez vous ouvert Docker Desktop ?"
      fi
      ;;
    4)
      exit 0
      ;;
    *)
      echo "Option invalide"
      ;;
  esac
done