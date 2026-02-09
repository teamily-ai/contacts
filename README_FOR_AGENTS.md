# Contacts Skill - Quick Reference for AI Agents

## When to Use This Skill

Use this skill whenever the user wants to:
- Save someone's contact information
- Look up a phone number, email, or other contact details
- Add notes or profile information about someone
- Update existing contact information
- Search through their contacts
- View all saved contacts
- Delete a contact

## Quick Command Reference

### Add a New Contact
```bash
python3 scripts/contacts.py add \
  --name "Full Name" \
  --phone "+1-555-0123" \
  --email "email@example.com" \
  --profile "Optional notes, role, company, etc."
```

**Note:** Only `--name` is required, all other fields are optional.

### Search Contacts
```bash
python3 scripts/contacts.py search "query"
```
Searches across name, phone, email, and profile fields.

### Get Full Contact Details
```bash
python3 scripts/contacts.py get "Full Name"
```
Returns complete information including timestamps.

### Update Contact
```bash
# Update specific fields
python3 scripts/contacts.py update "Full Name" --phone "+1-555-9999"
python3 scripts/contacts.py update "Full Name" --email "new@email.com"

# Append to profile
python3 scripts/contacts.py update "Full Name" --profile "Additional notes"

# Replace entire profile
python3 scripts/contacts.py update "Full Name" --profile "New profile" --replace
```

### List All Contacts
```bash
python3 scripts/contacts.py list
```

### Delete Contact
```bash
python3 scripts/contacts.py delete "Full Name"
```

## Example Interaction Flows

### User Says: "Save John's contact: +1-555-0123, john@example.com"

**You Should:**
1. Extract information: name="John", phone="+1-555-0123", email="john@example.com"
2. Run: `python3 scripts/contacts.py add --name "John" --phone "+1-555-0123" --email "john@example.com"`
3. Confirm: "✅ Saved John's contact with phone +1-555-0123 and email john@example.com"

### User Says: "What's Sarah's phone number?"

**You Should:**
1. Run: `python3 scripts/contacts.py search "Sarah"`
2. If found, extract and display: "Sarah's phone number is +1-555-0456"
3. If multiple matches, ask which Sarah they mean
4. If not found, say: "I don't have a contact named Sarah saved yet. Would you like to add one?"

### User Says: "Add a note about Mike: he prefers morning meetings"

**You Should:**
1. Run: `python3 scripts/contacts.py update "Mike" --profile "Prefers morning meetings"`
2. Confirm: "✅ Added note to Mike's profile: Prefers morning meetings"

### User Says: "Show me all my contacts"

**You Should:**
1. Run: `python3 scripts/contacts.py list`
2. Display the formatted output to the user

## Important Tips

### Always Collect Enough Information
- For add: At minimum get the person's name
- Encourage users to add at least one contact method (phone or email)
- Suggest adding profile notes for context

### Handle Name Matching Carefully
- Names are case-insensitive but must match exactly
- "John" != "John Smith"
- If search returns multiple results, ask user which one they mean
- Suggest using `list` command if user seems unsure of exact name

### Profile Information Best Practices
Encourage users to add useful context like:
- Where they met this person
- The person's role/company
- Communication preferences
- Special interests or topics they discuss
- Important dates or reminders

### Phone Number Format
Recommend including country code: `+1-555-0123` for US numbers

### Error Handling
- If contact not found, suggest searching first
- If adding duplicate, suggest using update instead
- If command fails, check the error message and guide user

## Data Storage Location

All contacts are stored in:
```
~/.claude/skills/contacts/contacts.json
```

This file is automatically created and managed. Users don't need to interact with it directly.

## Common User Requests and How to Handle Them

| User Request | Action | Command |
|-------------|--------|---------|
| "Save this contact..." | Add new | `add --name "..." --phone "..." --email "..."` |
| "What's [name]'s number?" | Search & extract | `search "name"` |
| "Update [name]'s email" | Update field | `update "name" --email "..."` |
| "Tell me about [name]" | Get full details | `get "name"` |
| "Show all contacts" | List all | `list` |
| "Delete [name]" | Remove contact | `delete "name"` |
| "Find all contacts at [company]" | Search by keyword | `search "company"` |

## Script Location

The skill is located in:
```
/home/q/code/skill-dev/contacts-skill/
```

When running commands, make sure to either:
1. Use full path: `python3 /home/q/code/skill-dev/contacts-skill/scripts/contacts.py`
2. Or change directory first: `cd /home/q/code/skill-dev/contacts-skill && python3 scripts/contacts.py`

## Testing

To test if the skill is working:
```bash
# Add a test contact
python3 scripts/contacts.py add --name "Test User" --phone "+1-555-9999"

# List to verify
python3 scripts/contacts.py list

# Clean up
python3 scripts/contacts.py delete "Test User"
```

## Troubleshooting

### "Contact not found"
- Try searching first to see exact names: `list` or `search "partial"`
- Check for typos in the name
- Names must match exactly (case-insensitive)

### "Contact already exists"
- This means a contact with that exact name already exists
- Use `update` command instead, or
- Delete the old contact first, or
- Use a more specific name

### Script errors
- Verify Python 3 is available: `python3 --version`
- Check that script is executable: `chmod +x scripts/contacts.py`
- Make sure you're in the correct directory

## Quick Checklist for Agents

Before calling this skill, make sure you:
- [ ] Identified that user wants to manage contact information
- [ ] Extracted all necessary information from user's message
- [ ] Chose the correct command (add/search/get/update/delete/list)
- [ ] Formatted the command correctly with proper flags
- [ ] Will report results back to user in clear, friendly language

## See Also

- `SKILL.md` - Complete detailed workflow documentation
- `README.md` - User-facing documentation
- `scripts/contacts.py` - Main script (includes --help for all commands)
