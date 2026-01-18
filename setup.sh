#!/bin/bash

# Python Terminal Browser Setup Script
# This script sets up the Python terminal browser with minimal dependencies

echo "Setting up Python Terminal Browser..."

# Check Python version
if ! command -v python3 &>/dev/null; then
	echo "❌ Python 3 is not installed. Please install Python 3 first."
	exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Found Python $PYTHON_VERSION"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
	echo "📦 Creating virtual environment..."
	python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies (minimal - only requests for enhanced functionality)
echo "📥 Installing dependencies..."
pip install requests beautifulsoup4

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 To run the browser:"
echo "   source venv/bin/activate"
echo "   python3 Browser.py"
echo ""
echo "💡 Or run directly:"
echo "   python3 Browser.py <url>"
echo ""
echo "📖 For help:"
echo "   python3 Browser.py --help"
