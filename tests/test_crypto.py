import unittest
import json
from cryptography.exceptions import InvalidTag
from vaultx.crypto import seal, unseal


class CryptoTests(unittest.TestCase):
    def test_roundtrip(self):
        data = {'example': {'password': 'secret'}}
        blob = seal(data, 'test passphrase')
        self.assertNotIn('secret', blob)
        self.assertEqual(unseal(blob, 'test passphrase'), data)

    def test_wrong_password(self):
        with self.assertRaises(InvalidTag):
            unseal(seal({}, 'correct'), 'wrong')

    def test_tampering(self):
        blob = json.loads(seal({}, 'correct'))
        blob['data'] = ('A' if blob['data'][0] != 'A' else 'B') + blob['data'][1:]
        with self.assertRaises(InvalidTag):
            unseal(json.dumps(blob), 'correct')
