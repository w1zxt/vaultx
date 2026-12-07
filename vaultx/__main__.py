import argparse
from getpass import getpass
from pathlib import Path
from cryptography.exceptions import InvalidTag
from .storage import load, save


def main():
    p = argparse.ArgumentParser(description='Experimental local encrypted password vault.')
    p.add_argument('--vault', type=Path, default=Path.home() / '.vaultx.json')
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('init')
    sub.add_parser('list')
    for command in ('add', 'get', 'remove'):
        s = sub.add_parser(command)
        s.add_argument('name')
    a = p.parse_args()
    password = getpass('Master password: ')
    try:
        if a.command == 'init':
            if len(password) < 12:
                raise ValueError('Use at least 12 characters')
            if password != getpass('Repeat master password: '):
                raise ValueError('Passwords do not match')
            save(a.vault, {}, password, create=True)
            return
        entries = load(a.vault, password)
        if a.command == 'list':
            for name in sorted(entries):
                print(name)
        elif a.command == 'get':
            if a.name not in entries:
                raise ValueError('Entry not found')
            if input('Display secret on terminal? [y/N] ').lower() == 'y':
                print(entries[a.name]['password'])
        elif a.command == 'add':
            if a.name in entries:
                raise ValueError('Entry exists; remove it first')
            entries[a.name] = {'password': getpass('Entry password: ')}
            save(a.vault, entries, password)
        else:
            if a.name not in entries:
                raise ValueError('Entry not found')
            del entries[a.name]
            save(a.vault, entries, password)
    except InvalidTag:
        p.exit(1, 'Wrong password or modified vault\n')
    except (OSError, ValueError, KeyError) as e:
        p.exit(1, str(e) + '\n')


if __name__ == '__main__':
    main()
