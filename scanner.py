import socket
import sys
from datetime import datetime
import argparse  # Module requis pour l'exercice CLI

# ==========================================`
# 1. CONFIGURATION DE LA CIBLE (CLI)
# ==========================================`
# Initialisation du gestionnaire d'arguments
parser = argparse.ArgumentParser(description="Scanner de ports TCP - TP6")

# Ajout de l'argument obligatoire -t / --target
parser.add_argument("-t", "--target", dest="cible", required=True,
                    help="Adresse IP ou nom de domaine de la cible (ex: 192.168.1.10)")

# Si l'argument -t est absent, argparse intercepte automatiquement 
# et affiche un message d'erreur clair dans le terminal.
args = parser.parse_args()

try:
    # Résolution DNS de la cible (convertit un domaine en IP, ou valide l'IP)
    ip_cible = socket.gethostbyname(args.cible)
except socket.gaierror:
    print("\n[-] Erreur : Impossible de résoudre le nom d'hôte ou l'adresse IP.")
    sys.exit()

print("-" * 50)
print(f"[*] Scan de la cible : {ip_cible}")
print(f"[*] Heure de début : {datetime.now()}")
print("-" * 50)

# ==========================================`
# 2. BOUCLE DE SCAN (TCP Connect Scan)
# ==========================================`
try:
    # Plage de ports du TP (de 20 à 1024)
    # ASTUCE : Pour tester avec ton serveur du TP5, passe la plage à (20, 10001)
    for port in range(20, 1025):
        # Création du socket TCP (IPv4, STREAM)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Timeout court pour éviter que le script ne stagne sur un port fermé
        sock.settimeout(0.5) 
        
        # connect_ex renvoie 0 si la poignée de main TCP réussit
        resultat = sock.connect_ex((ip_cible, port))
        
        if resultat == 0:
            print(f"[+] Le port {port} est OUVERT")
            
        sock.close()

except KeyboardInterrupt:
    print("\n[-] Scan interrompu par l'utilisateur (Ctrl+C).")
    sys.exit()
except socket.error:
    print("\n[-] Impossible de se connecter au serveur.")
    sys.exit()

print("-" * 50)
print("[*] Scan terminé.")
