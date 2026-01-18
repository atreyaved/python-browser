#!/bin/bash

# Python GTK Browser Setup Script
# This script installs the necessary dependencies for the Python GTK browser

echo "Setting up Python GTK Browser..."

# Detect package manager and install dependencies
if command -v apt-get &>/dev/null; then
	echo "Detected Debian/Ubuntu system"
	sudo apt-get update
	sudo apt-get install -y python3 python3-pip python3-gi gir1.2-webkit2-4.0
elif command -v pacman &>/dev/null; then
	echo "Detected Arch Linux system"
	sudo pacman -S --needed python python-pip python-gobject webkit2gtk
elif command -v dnf &>/dev/null; then
	echo "Detected Fedora system"
	sudo dnf install -y python3 python3-pip python3-gobject webkit2gtk3
elif command -v yum &>/dev/null; then
	echo "Detected RHEL/CentOS system"
	sudo yum install -y python3 python3-pip python3-gobject webkit2gtk3
else
	echo "Unsupported package manager. Please install manually:"
	echo "- Python 3"
	echo "- PyGObject (python3-gobject)"
	echo "- WebKit2GTK (gir1.2-webkit2-4.0 or webkit2gtk)"
	exit 1
fi

echo "Setup complete! Run 'python3 Browser.py' to start the browser."
