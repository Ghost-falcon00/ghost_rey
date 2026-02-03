#!/bin/bash

# XRey Panel - One Command Installer
# Usage: bash <(curl -s https://raw.githubusercontent.com/Ghost-falcon00/ghost_rey/main/install.sh)

RED='\033[0;31m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${CYAN}
#########################################################################
#           XRey VPN Panel Installer                                    #
#########################################################################
${NC}"

# 1. Setup Environment
# Check if we are in the repo, if not clone it
if [ ! -f "docker-compose.yml" ]; then
    echo -e "${GREEN}Cloning XRey Repository...${NC}"
    if command -v git &> /dev/null; then
        git clone https://github.com/Ghost-falcon00/ghost_rey.git xrey
        cd xrey || exit
    else
        echo "Git not found. Installing Git..."
        apt-get update && apt-get install -y git
        git clone https://github.com/Ghost-falcon00/ghost_rey.git xrey
        cd xrey || exit
    fi
fi

# 2. Interactive Prompts
current_domain=""
if [ -f .env ]; then
    current_domain=$(grep DOMAIN .env | cut -d '=' -f2)
fi

echo -e "${GREEN}Please enter the installation details:${NC}"

read -p "Domain Name (e.g., panel.example.com) [${current_domain}]: " DOMAIN
DOMAIN=${DOMAIN:-$current_domain}

read -p "Admin Username [admin]: " ADMIN_USER
ADMIN_USER=${ADMIN_USER:-admin}

read -p "Admin Password [random]: " ADMIN_PASS
if [ -z "$ADMIN_PASS" ]; then
    ADMIN_PASS=$(openssl rand -base64 12)
    echo "Generated Password: $ADMIN_PASS"
fi

# 3. Docker Installation
if ! command -v docker &> /dev/null; then
    echo -e "${GREEN}Installing Docker...${NC}"
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    rm get-docker.sh
else
    echo "Docker is already installed."
fi

# 4. Generate Configuration
echo "Writing configuration..."
cat > .env <<EOF
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=xrey
DOMAIN=$DOMAIN
ADMIN_USERNAME=$ADMIN_USER
ADMIN_PASSWORD=$ADMIN_PASS
SECRET_KEY=$(openssl rand -hex 32)
EOF

# 5. SSL Certificate (Certbot Standalone)
# Stop any existing servers on port 80
docker compose down &> /dev/null
systemctl stop nginx &> /dev/null

if [ ! -d "./certs/live/$DOMAIN" ]; then
    echo -e "${GREEN}Obtaining SSL Certificate for $DOMAIN...${NC}"
    # We use a temporary standalone certbot run
    # Note: In a real automated script we might handle this inside docker-compose with a challange
    # For MVP we try standalone if port 80 is free
    docker run --rm -p 80:80 -v $(pwd)/certs:/etc/letsencrypt certbot/certbot certonly --standalone -d $DOMAIN --non-interactive --agree-tos -m admin@$DOMAIN --keep-until-expiring
else
    echo "SSL Certificate already exists."
fi

# 6. Start Services
echo -e "${GREEN}Starting XRey Panel...${NC}"
docker compose up -d --build

# 7. Final Output
echo -e "
${CYAN}#########################################################################
#           Installation Complete!                                      #
#########################################################################${NC}

Panel URL:    https://${DOMAIN}
Admin User:   ${ADMIN_USER}
Admin Pass:   ${ADMIN_PASS}

${GREEN}Enjoy your freedom!${NC}
"
