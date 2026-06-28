# TP6 - TCP Connect Scanner en Python

Ce dépôt contient le livrable pour le TP6 de programmation réseau et cybersécurité. L'objectif est de concevoir un scanner de ports flexible en utilisant le module `socket` et d'automatiser son exécution avec GitHub Actions.

## Fonctionnalités
- **Scan TCP Connect** complet (Poignée de main Three-Way Handshake).
- **Interface CLI** dynamique utilisant le module `argparse` (Option `-t` obligatoire).
- **Gestion des exceptions** (Interruption utilisateur Ctrl+C, erreurs de résolution DNS).
- **Intégration Continue (CI/CD)** via GitHub Actions pour automatiser les tests.

## Utilisation

```bash
python scanner.py -t 127.0.0.1

##Résultat d'exécution (Local)

--------------------------------------------------
[*] Scan de la cible : 127.0.0.1
[*] Heure de début : 2026-06-28 16:59:47
--------------------------------------------------
--------------------------------------------------
[*] Scan terminé.

*Pour sauvegarder et quitter nano : Appuie sur `Ctrl+O`, puis `Entrée`, et enfin `Ctrl+X`.*

---

### Étape 3 : Envoyer le README sur GitHub

Maintenant, tape ces trois commandes pour mettre à jour ton dépôt en ligne :

1. **Ajouter le fichier au suivi Git :**
   ```bash
   git add README.md


