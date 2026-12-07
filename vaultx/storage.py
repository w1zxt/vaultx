import os
import tempfile
from pathlib import Path
from .crypto import seal, unseal


def load(path, password):
    path = Path(path)
    if path.stat().st_size > 16_000_000:
        raise ValueError('Vault too large')
    return unseal(path.read_text(encoding='utf-8'), password)


def save(path, entries, password, create=False):
    path = Path(path)
    data = seal(entries, password)
    if create:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        return
    fd, temp = tempfile.mkstemp(prefix='.vaultx-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)
