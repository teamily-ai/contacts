#!/bin/bash
# Demo script for Contacts Skill
# This script demonstrates all the features of the contacts skill

set -e

echo "======================================"
echo "  📇 Contacts Skill Demo"
echo "======================================"
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

echo "1️⃣  Adding contacts..."
echo ""

python3 scripts/contacts.py add \
  --name "Alice Johnson" \
  --phone "+1-555-0199" \
  --email "alice@techstartup.com" \
  --profile "Product Manager at StartupXYZ, expert in AI/ML, met at Tech Summit 2024"

echo ""

python3 scripts/contacts.py add \
  --name "Bob Wilson" \
  --phone "+1-555-0234" \
  --email "bob@example.com" \
  --profile "CTO at TechCorp, loves discussing blockchain"

echo ""

python3 scripts/contacts.py add \
  --name "Carol Davis" \
  --phone "+1-555-0567" \
  --email "carol@company.org" \
  --profile "CEO at InnovateCo, passionate about sustainability"

echo ""
echo "======================================"
echo "2️⃣  Listing all contacts..."
echo "======================================"
echo ""

python3 scripts/contacts.py list

echo ""
echo "======================================"
echo "3️⃣  Searching for a contact..."
echo "======================================"
echo ""

python3 scripts/contacts.py search "Alice"

echo ""
echo "======================================"
echo "4️⃣  Getting full contact details..."
echo "======================================"
echo ""

python3 scripts/contacts.py get "Bob Wilson"

echo ""
echo "======================================"
echo "5️⃣  Updating contact information..."
echo "======================================"
echo ""

python3 scripts/contacts.py update "Bob Wilson" --profile "Now working at BigTech Inc. as VP of Engineering"

echo ""
echo "======================================"
echo "6️⃣  Searching by profile keywords..."
echo "======================================"
echo ""

python3 scripts/contacts.py search "CEO"

echo ""
echo "======================================"
echo "7️⃣  Viewing updated contact..."
echo "======================================"
echo ""

python3 scripts/contacts.py get "Bob Wilson"

echo ""
echo "======================================"
echo "🎉 Demo complete!"
echo "======================================"
echo ""
echo "To clean up demo data, run:"
echo "  python3 scripts/contacts.py delete 'Alice Johnson'"
echo "  python3 scripts/contacts.py delete 'Bob Wilson'"
echo "  python3 scripts/contacts.py delete 'Carol Davis'"
echo ""
echo "Or delete all data:"
echo "  rm ~/.claude/skills/contacts/contacts.json"
echo ""
