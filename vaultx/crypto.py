import base64
import json
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

AAD = b'VaultX-v1'


def key(password, salt):
    return Scrypt(salt=salt, length=32, n=2**15, r=8, p=1).derive(password.encode('utf-8'))


def b64(data):
    return base64.b64encode(data).decode('ascii')


def unb64(value):
    return base64.b64decode(value, validate=True)


def seal(entries, password):
    salt, nonce = os.urandom(16), os.urandom(12)
    plain = json.dumps(entries, ensure_ascii=False).encode('utf-8')
    encrypted = AESGCM(key(password, salt)).encrypt(nonce, plain, AAD)
    return json.dumps({'version': 1, 'salt': b64(salt), 'nonce': b64(nonce), 'data': b64(encrypted)})


def unseal(blob, password):
    data = json.loads(blob)
    if data['version'] != 1:
        raise ValueError('Unsupported vault version')
    salt, nonce = unb64(data['salt']), unb64(data['nonce'])
    if len(salt) != 16 or len(nonce) != 12:
        raise ValueError('Invalid vault')
    plain = AESGCM(key(password, salt)).decrypt(nonce, unb64(data['data']), AAD)
    entries = json.loads(plain)
    if not isinstance(entries, dict):
        raise ValueError('Invalid vault data')
    return entries
