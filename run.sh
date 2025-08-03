#!/bin/bash

# AWS S3 Photo Gallery - Run Script
# This script helps set up and run the photo gallery application

# Text colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}=== AWS S3 Photo Gallery ====${NC}\n"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed. Please install Python 3 and try again.${NC}"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Virtual environment not found. Creating one...${NC}"
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to create virtual environment. Please install venv package and try again.${NC}"
        exit 1
    fi
    echo -e "${GREEN}Virtual environment created successfully.${NC}"
fi

# Activate virtual environment
echo "Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # Unix/Linux/MacOS
    source venv/bin/activate
fi

if [ $? -ne 0 ]; then
    echo -e "${RED}Failed to activate virtual environment.${NC}"
    exit 1
fi
echo -e "${GREEN}Virtual environment activated.${NC}"

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo -e "${RED}Failed to install dependencies.${NC}"
    exit 1
fi
echo -e "${GREEN}Dependencies installed successfully.${NC}"

# Run initialization script
echo -e "\nRunning initialization script..."
python init.py
INIT_STATUS=$?

if [ $INIT_STATUS -ne 0 ]; then
    echo -e "${RED}Initialization failed. Please fix the issues and try again.${NC}"
    exit 1
fi

# Ask user if they want to run the application
echo -e "\n${YELLOW}Do you want to run the application now? (y/n)${NC}"
read -r answer

if [[ "$answer" =~ ^[Yy]$ ]]; then
    echo -e "${BLUE}Starting the application...${NC}"
    python app.py
else
    echo -e "${BLUE}You can run the application later with: python app.py${NC}"
fi

# Deactivate virtual environment
deactivate
