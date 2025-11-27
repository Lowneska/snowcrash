#!/bin/bash

GREEN='\033[0;32m'
NC='\033[0m'

echo -e "${GREEN}[+] Création du dossier de session...${NC}"
mkdir -p john-session

echo -e "${GREEN}[+] Construction de l'image Docker...${NC}"
docker build -t john-runner .

echo -e "${GREEN}[+] Lancement de John the Ripper...${NC}"
docker run --name john-save \
  -v $(pwd):/john \
  -v $(pwd)/john-session:/root/.john \
  john-runner

echo -e "${GREEN}[+] Affichage du mot de passe trouvé...${NC}"
docker start john-save > /dev/null
docker exec -it john-save john hash.txt --show

echo -e "${GREEN}[✓] Terminé.${NC}"