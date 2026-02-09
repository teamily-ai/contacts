# Contacts Skill - Quick Start Guide

## 🚀 Installation

```bash
cd contacts-skill
./install.sh
```

Or manually:
```bash
mkdir -p ~/.claude/skills/contacts
cp -r * ~/.claude/skills/contacts/
chmod +x ~/.claude/skills/contacts/scripts/contacts.py
```

## 📋 Basic Commands

### Add Contact
```bash
python3 scripts/contacts.py add --name "John Doe" --phone "+1-555-0123" --email "john@example.com"
```

### Search
```bash
python3 scripts/contacts.py search "John"
```

### List All
```bash
python3 scripts/contacts.py list
```

### Get Details
```bash
python3 scripts/contacts.py get "John Doe"
```

### Update
```bash
python3 scripts/contacts.py update "John Doe" --email "newemail@example.com"
```

### Delete
```bash
python3 scripts/contacts.py delete "John Doe"
```

## 🎯 For AI Agents

When a user says something like:
- "Save Mike's contact: +1-555-0123"
- "What's Sarah's email?"
- "Show me all my contacts"

Use the appropriate command from above and return a clear, friendly response.

## 📚 Documentation

- **README.md** - Complete user documentation
- **SKILL.md** - Detailed agent workflow guide
- **README_FOR_AGENTS.md** - Quick agent reference
- **demo.sh** - Interactive demo of all features

## 🧪 Try the Demo

```bash
./demo.sh
```

This will demonstrate all features with sample data.

## 💾 Data Storage

Contacts are stored in:
```
~/.claude/skills/contacts/contacts.json
```

## ⚙️ Requirements

- Python 3.7 or higher
- No external dependencies

## 📞 Usage Examples

### Example 1: Quick Save
```bash
# User: "Save Bob's number: +1-555-9999"
python3 scripts/contacts.py add --name "Bob" --phone "+1-555-9999"
# Response: "✅ Saved Bob's contact with phone +1-555-9999"
```

### Example 2: Detailed Contact
```bash
python3 scripts/contacts.py add \
  --name "Alice Johnson" \
  --phone "+1-555-0199" \
  --email "alice@startup.com" \
  --profile "CTO at StartupXYZ, met at conference, loves AI/ML"
```

### Example 3: Search and Update
```bash
# Find contact
python3 scripts/contacts.py search "Alice"

# Update their info
python3 scripts/contacts.py update "Alice Johnson" \
  --profile "Now VP of Engineering at BigTech"
```

## 🎨 Features

- ✅ Add contacts with name, phone, email, and profile
- ✅ Search across all fields
- ✅ View complete contact details
- ✅ Update any field
- ✅ List all contacts
- ✅ Delete contacts
- ✅ JSON-based storage
- ✅ No external dependencies
- ✅ Simple CLI interface

## 🔒 Privacy

- All data stored locally
- No cloud sync
- No external API calls
- You control your data

## 📖 Help

Run any command with `--help` for detailed usage:
```bash
python3 scripts/contacts.py --help
python3 scripts/contacts.py add --help
python3 scripts/contacts.py search --help
```

## 🤝 Contributing

This skill is open source under MIT license. Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Fork and customize

Enjoy using the Contacts Skill! 📇
