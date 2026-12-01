#!/usr/bin/env python3
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from datetime import datetime, timedelta
import os

# Répertoire de sortie
CERT_DIR = os.path.join(os.path.dirname(__file__), 'certs')
os.makedirs(CERT_DIR, exist_ok=True)

print("[*] Génération des certificats TLS pour EMQX...")

# Générer CA
ca_key = rsa.generate_private_key(public_exponent=65537, key_size=2048, backend=default_backend())
ca_cert = x509.CertificateBuilder().subject_name(
    x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "EMQX-CA")])
).issuer_name(
    x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "EMQX-CA")])
).public_key(ca_key.public_key()).serial_number(x509.random_serial_number()
).not_valid_before(datetime.utcnow()).not_valid_after(datetime.utcnow() + timedelta(days=3650)
).add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True
).sign(ca_key, hashes.SHA256(), default_backend())

# Générer certificat serveur
server_key = rsa.generate_private_key(public_exponent=65537, key_size=2048, backend=default_backend())
server_cert = x509.CertificateBuilder().subject_name(
    x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "emqx")])
).issuer_name(
    x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "EMQX-CA")])
).public_key(server_key.public_key()).serial_number(x509.random_serial_number()
).not_valid_before(datetime.utcnow()).not_valid_after(datetime.utcnow() + timedelta(days=365)
).sign(ca_key, hashes.SHA256(), default_backend())

# Sauvegarder
with open(os.path.join(CERT_DIR, 'ca.crt'), 'wb') as f: f.write(ca_cert.public_bytes(serialization.Encoding.PEM))
with open(os.path.join(CERT_DIR, 'server.crt'), 'wb') as f: f.write(server_cert.public_bytes(serialization.Encoding.PEM))
with open(os.path.join(CERT_DIR, 'server.key'), 'wb') as f: f.write(server_key.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()))

# Générer également les fichiers PEM attendus par certains listeners EMQX
with open(os.path.join(CERT_DIR, 'cacert.pem'), 'wb') as f: f.write(ca_cert.public_bytes(serialization.Encoding.PEM))
with open(os.path.join(CERT_DIR, 'cert.pem'), 'wb') as f: f.write(server_cert.public_bytes(serialization.Encoding.PEM))
with open(os.path.join(CERT_DIR, 'key.pem'), 'wb') as f: f.write(server_key.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()))

print(f"[✓] Certificats générés dans: {CERT_DIR}")
print("Prêt à lancer: docker compose up --build")