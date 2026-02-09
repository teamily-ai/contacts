#!/bin/bash
# Installation script for Contacts Skill

set -e

echo "📇 Installing Contacts Skill..."

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Define target directory
TARGET_DIR="$HOME/.claude/skills/contacts"

echo "📁 Creating skill directory at $TARGET_DIR"
mkdir -p "$TARGET_DIR"

# Copy files
echo "📋 Copying skill files..."
cp -r "$SCRIPT_DIR"/* "$TARGET_DIR/"

# Make scripts executable
echo "🔐 Making scripts executable..."
chmod +x "$TARGET_DIR/scripts/contacts.py"

# Create data directory
echo "💾 Creating data directory..."
mkdir -p "$TARGET_DIR"

echo ""
echo "✅ Installation complete!"
echo ""
echo "📇 Contacts Skill is now installed at: $TARGET_DIR"
echo ""
echo "Quick test:"
echo "  cd $TARGET_DIR"
echo "  python3 scripts/contacts.py add --name 'Test' --phone '+1-555-0000'"
echo "  python3 scripts/contacts.py list"
echo "  python3 scripts/contacts.py delete 'Test'"
echo ""
echo "For more information, see:"
echo "  - README.md - User documentation"
echo "  - SKILL.md - Complete workflow guide"
echo "  - README_FOR_AGENTS.md - Quick reference for AI agents"
echo ""
