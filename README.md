# Contacts Skill

Smart contact management for Claude AI agents. Store, search, and organize contact information with detailed profiles.

## Features

- 📇 **Store Contacts** - Save names, phones, emails, and profiles
- 🔍 **Smart Search** - Find contacts by any field
- ✏️ **Easy Updates** - Modify contact information anytime
- 📋 **List View** - See all contacts in organized format
- 🗑️ **Clean Deletion** - Remove contacts when needed
- 💾 **Local Storage** - All data stored securely on your machine

## Quick Start

### Installation

```bash
# Clone or copy this skill to your Claude skills directory
cd ~/.claude/skills/contacts

# Make the script executable
chmod +x scripts/contacts.py

# No additional dependencies needed!
```

### Basic Usage

```bash
# Add a contact
python scripts/contacts.py add \
  --name "Alice Johnson" \
  --phone "+1-555-0199" \
  --email "alice@example.com" \
  --profile "Product Manager at TechCo"

# Search contacts
python scripts/contacts.py search "Alice"

# List all contacts
python scripts/contacts.py list

# Get full details
python scripts/contacts.py get "Alice Johnson"

# Update information
python scripts/contacts.py update "Alice Johnson" --phone "+1-555-0200"

# Delete contact
python scripts/contacts.py delete "Alice Johnson"
```

## Usage Examples

### Adding Contacts with Rich Profiles

```bash
python scripts/contacts.py add \
  --name "Bob Wilson" \
  --phone "+1-555-0234" \
  --email "bob@startup.io" \
  --profile "CTO at StartupXYZ, expert in ML/AI, met at Tech Summit 2024. Prefers morning meetings, loves coffee."
```

### Searching Contacts

```bash
# Search by name
python scripts/contacts.py search "Bob"

# Search by email domain
python scripts/contacts.py search "@startup.io"

# Search by profile keywords
python scripts/contacts.py search "CTO"
```

### Updating Contact Information

```bash
# Update phone number
python scripts/contacts.py update "Bob Wilson" --phone "+1-555-9999"

# Add to profile (appends)
python scripts/contacts.py update "Bob Wilson" --profile "Now at BigTech Inc."

# Replace profile completely
python scripts/contacts.py update "Bob Wilson" --profile "New complete profile" --replace
```

## Data Storage

All contacts are stored in:
```
~/.claude/skills/contacts/contacts.json
```

**Data Format:**
```json
{
  "contacts": [
    {
      "id": "uuid",
      "name": "Alice Johnson",
      "phone": "+1-555-0199",
      "email": "alice@example.com",
      "profile": "Product Manager at TechCo",
      "created_at": "2024-02-09T10:30:45.123Z",
      "updated_at": "2024-02-09T10:30:45.123Z"
    }
  ]
}
```

## For AI Agents

When users want to manage contacts, this skill provides:

1. **Add contacts** - `contacts.py add --name "Name" --phone "+1-555-0123" --email "user@example.com"`
2. **Search contacts** - `contacts.py search "query"`
3. **Get details** - `contacts.py get "Name"`
4. **Update info** - `contacts.py update "Name" --phone "new-phone"`
5. **List all** - `contacts.py list`
6. **Delete** - `contacts.py delete "Name"`

See `SKILL.md` for complete agent workflow and best practices.

## Command Reference

### Add Contact
```bash
contacts.py add --name NAME [--phone PHONE] [--email EMAIL] [--profile PROFILE]
```

### Search Contacts
```bash
contacts.py search QUERY
```

### Get Contact Details
```bash
contacts.py get NAME
```

### Update Contact
```bash
contacts.py update NAME [--phone PHONE] [--email EMAIL] [--profile PROFILE] [--replace]
```

### List All Contacts
```bash
contacts.py list
```

### Delete Contact
```bash
contacts.py delete NAME
```

## Tips & Best Practices

### Profile Information Ideas
- Where you met them
- Their company and role
- Communication preferences (email vs phone, morning vs afternoon)
- Special interests or conversation topics
- Important dates (birthday, work anniversary)
- Meeting notes and context

### Phone Number Format
Recommended format with country code:
- US: `+1-555-0123`
- UK: `+44-20-1234-5678`
- China: `+86-138-0013-8000`

### Search Tips
- Search works across all fields
- Use partial matches: "john" finds "John Smith"
- Search by domain: "@company.com" finds all company contacts
- Search by keywords in profiles

## Backup & Security

### Backup Your Contacts
```bash
# Backup contacts
cp ~/.claude/skills/contacts/contacts.json ~/contacts-backup.json

# Restore from backup
cp ~/contacts-backup.json ~/.claude/skills/contacts/contacts.json
```

### Privacy
- All data stored locally
- No cloud sync or external transmission
- You control your data completely

## Troubleshooting

### Contact Not Found
```bash
# List all contacts to see exact names
python scripts/contacts.py list

# Try searching with partial name
python scripts/contacts.py search "partial"
```

### Reset Database
```bash
# Backup first!
cp ~/.claude/skills/contacts/contacts.json ~/contacts-backup.json

# Create fresh empty database
echo '{"contacts":[]}' > ~/.claude/skills/contacts/contacts.json
```

## Development

### Running Tests
```bash
# Add test contact
python scripts/contacts.py add --name "Test User" --phone "+1-555-9999"

# Verify it works
python scripts/contacts.py list

# Clean up
python scripts/contacts.py delete "Test User"
```

## License

MIT License - Free to use and modify

## Support

- Report issues on GitHub
- See SKILL.md for detailed AI agent usage
- Contribute improvements via pull requests

## Future Enhancements

Coming soon:
- Import from CSV/vCard
- Export to various formats
- Contact groups/tags
- Birthday reminders
- Duplicate detection and merging
- Photo attachments
