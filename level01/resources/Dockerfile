FROM kalilinux/kali-rolling

# Met à jour et installe John + wordlists
RUN apt update && \
    apt install -y john wordlists && \
    gunzip /usr/share/wordlists/rockyou.txt.gz

# Crée un répertoire de travail
WORKDIR /john

# Copie ton fichier de hash depuis le dossier où tu fais le build
COPY hash.txt .

CMD ["john", "hash.txt", "--wordlist=/usr/share/wordlists/rockyou.txt"]
