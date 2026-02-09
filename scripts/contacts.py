#!/usr/bin/env python3
"""
Contacts Management Script
Manages a local contact database with add, search, update, and delete operations.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import uuid

# Default data directory
DATA_DIR = Path.home() / ".claude" / "skills" / "contacts"
CONTACTS_FILE = DATA_DIR / "contacts.json"


class ContactsManager:
    """Manages contact data operations."""

    def __init__(self, data_file: Path = CONTACTS_FILE):
        """Initialize contacts manager with data file."""
        self.data_file = data_file
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self.contacts = self._load_contacts()

    def _load_contacts(self) -> List[Dict]:
        """Load contacts from JSON file."""
        if not self.data_file.exists():
            return []

        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('contacts', [])
        except json.JSONDecodeError:
            print(f"⚠️  Warning: Could not parse {self.data_file}. Starting with empty contacts.")
            return []
        except Exception as e:
            print(f"❌ Error loading contacts: {e}")
            return []

    def _save_contacts(self) -> bool:
        """Save contacts to JSON file."""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump({'contacts': self.contacts}, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"❌ Error saving contacts: {e}")
            return False

    def add_contact(self, name: str, phone: Optional[str] = None,
                   email: Optional[str] = None, profile: Optional[str] = None) -> Dict:
        """Add a new contact."""
        # Check if contact already exists
        existing = self._find_contact_by_name(name)
        if existing:
            print(f"⚠️  Contact '{name}' already exists. Use 'update' to modify.")
            return existing

        contact = {
            'id': str(uuid.uuid4()),
            'name': name,
            'phone': phone or '',
            'email': email or '',
            'profile': profile or '',
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }

        self.contacts.append(contact)
        if self._save_contacts():
            print(f"✅ Contact added successfully!\n")
            self._print_contact(contact)
            return contact
        else:
            self.contacts.pop()  # Rollback
            return None

    def search_contacts(self, query: str) -> List[Dict]:
        """Search contacts by any field."""
        query_lower = query.lower()
        results = []

        for contact in self.contacts:
            # Search in all fields
            if (query_lower in contact['name'].lower() or
                query_lower in contact['phone'].lower() or
                query_lower in contact['email'].lower() or
                query_lower in contact['profile'].lower()):
                results.append(contact)

        return results

    def _find_contact_by_name(self, name: str) -> Optional[Dict]:
        """Find exact contact by name (case-insensitive)."""
        name_lower = name.lower()
        for contact in self.contacts:
            if contact['name'].lower() == name_lower:
                return contact
        return None

    def get_contact(self, name: str) -> Optional[Dict]:
        """Get contact by exact name."""
        return self._find_contact_by_name(name)

    def update_contact(self, name: str, phone: Optional[str] = None,
                      email: Optional[str] = None, profile: Optional[str] = None,
                      replace_profile: bool = False) -> Optional[Dict]:
        """Update an existing contact."""
        contact = self._find_contact_by_name(name)
        if not contact:
            print(f"❌ Contact '{name}' not found.")
            return None

        # Update fields if provided
        if phone is not None:
            contact['phone'] = phone
        if email is not None:
            contact['email'] = email
        if profile is not None:
            if replace_profile:
                contact['profile'] = profile
            else:
                # Append to existing profile
                if contact['profile']:
                    contact['profile'] += f"\n{profile}"
                else:
                    contact['profile'] = profile

        contact['updated_at'] = datetime.now().isoformat()

        if self._save_contacts():
            print(f"✅ Contact updated successfully!\n")
            self._print_contact(contact)
            return contact
        return None

    def delete_contact(self, name: str) -> bool:
        """Delete a contact by name."""
        contact = self._find_contact_by_name(name)
        if not contact:
            print(f"❌ Contact '{name}' not found.")
            return False

        self.contacts = [c for c in self.contacts if c['id'] != contact['id']]

        if self._save_contacts():
            print(f"✅ Contact '{name}' deleted successfully.")
            return True
        return False

    def list_contacts(self) -> List[Dict]:
        """List all contacts."""
        return self.contacts

    def _print_contact(self, contact: Dict):
        """Print formatted contact information."""
        print(f"📇 {contact['name']}")
        if contact['phone']:
            print(f"   Phone: {contact['phone']}")
        if contact['email']:
            print(f"   Email: {contact['email']}")
        if contact['profile']:
            print(f"   Profile: {contact['profile'][:100]}{'...' if len(contact['profile']) > 100 else ''}")
        print()

    def _print_contact_full(self, contact: Dict):
        """Print full contact details."""
        print(f"\n📇 Contact Details\n")
        print(f"Name: {contact['name']}")
        if contact['phone']:
            print(f"Phone: {contact['phone']}")
        if contact['email']:
            print(f"Email: {contact['email']}")
        if contact['profile']:
            print(f"\nProfile:\n{contact['profile']}")
        print(f"\nCreated: {contact['created_at']}")
        print(f"Updated: {contact['updated_at']}")
        print()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Contact Management System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Add a new contact
  contacts.py add --name "John Smith" --phone "+1-555-0123" --email "john@example.com"

  # Search contacts
  contacts.py search "John"

  # List all contacts
  contacts.py list

  # Get contact details
  contacts.py get "John Smith"

  # Update contact
  contacts.py update "John Smith" --email "john.new@example.com"

  # Delete contact
  contacts.py delete "John Smith"
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new contact')
    add_parser.add_argument('--name', required=True, help='Contact name')
    add_parser.add_argument('--phone', help='Phone number')
    add_parser.add_argument('--email', help='Email address')
    add_parser.add_argument('--profile', help='Profile information or notes')

    # Search command
    search_parser = subparsers.add_parser('search', help='Search contacts')
    search_parser.add_argument('query', help='Search query')

    # Get command
    get_parser = subparsers.add_parser('get', help='Get contact details')
    get_parser.add_argument('name', help='Contact name')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a contact')
    update_parser.add_argument('name', help='Contact name')
    update_parser.add_argument('--phone', help='New phone number')
    update_parser.add_argument('--email', help='New email address')
    update_parser.add_argument('--profile', help='Profile information to add/update')
    update_parser.add_argument('--replace', action='store_true',
                              help='Replace profile instead of appending')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a contact')
    delete_parser.add_argument('name', help='Contact name')

    # List command
    list_parser = subparsers.add_parser('list', help='List all contacts')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    # Initialize contacts manager
    manager = ContactsManager()

    # Execute command
    if args.command == 'add':
        manager.add_contact(args.name, args.phone, args.email, args.profile)

    elif args.command == 'search':
        results = manager.search_contacts(args.query)
        if results:
            print(f"\n📇 Found {len(results)} contact(s):\n")
            for contact in results:
                manager._print_contact(contact)
        else:
            print(f"❌ No contacts found matching '{args.query}'")

    elif args.command == 'get':
        contact = manager.get_contact(args.name)
        if contact:
            manager._print_contact_full(contact)
        else:
            print(f"❌ Contact '{args.name}' not found")

    elif args.command == 'update':
        manager.update_contact(args.name, args.phone, args.email,
                             args.profile, args.replace)

    elif args.command == 'delete':
        manager.delete_contact(args.name)

    elif args.command == 'list':
        contacts = manager.list_contacts()
        if contacts:
            print(f"\n📇 All Contacts ({len(contacts)} total)\n")
            for i, contact in enumerate(contacts, 1):
                print(f"{i}. {contact['name']}")
                if contact['phone']:
                    print(f"   Phone: {contact['phone']}")
                if contact['email']:
                    print(f"   Email: {contact['email']}")
                print()
        else:
            print("📇 No contacts saved yet.")
            print("\nAdd your first contact with:")
            print('  contacts.py add --name "John Doe" --phone "+1-555-0123"')

    return 0


if __name__ == '__main__':
    sys.exit(main())
