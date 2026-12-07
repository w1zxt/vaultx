# VaultX

## Русский

Экспериментальное локальное хранилище паролей с AES-256-GCM, derivation ключа scrypt и атомарной записью. CLI запрашивает мастер-пароль без отображения. Не прошло независимый аудит безопасности; не используйте для важных реальных паролей. Запускайте только один экземпляр одновременно.

Python 3.11+. Запуск из корня:

```bash
pip install -r requirements.txt
python -m vaultx init
python -m vaultx add example
python -m vaultx list
python -m vaultx get example
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Experimental local password vault using AES-256-GCM, scrypt key derivation and atomic writes. CLI prompts for a hidden master password. Not independently security-audited; do not use for important real credentials. Run only one instance at a time.

Python 3.11+. Run from the repository root:

```bash
pip install -r requirements.txt
python -m vaultx init
python -m vaultx add example
python -m vaultx list
python -m vaultx get example
```

Tests: `python -m unittest discover -s tests -v`.

Early portfolio release / Первая версия для портфолио.
