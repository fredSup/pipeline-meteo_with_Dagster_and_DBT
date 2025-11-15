# Étape 1 : Image Python de base
FROM python:3.10-slim

# Étape 2 : Créer le répertoire de travail
WORKDIR /opt/dagster

# Étape 3 : Copier tout le projet dans le conteneur
COPY . .  
# Étape 4 : Installer les dépendances
RUN pip install -r requirements.txt

# Étape 5 : Exposer le port du serveur Web
EXPOSE 3000

# Étape 6 : Démarrer le serveur Web de Dagster
CMD ["dagster-webserver", "-w", "workspace.yaml", "--host", "0.0.0.0", "--port", "3000"]
