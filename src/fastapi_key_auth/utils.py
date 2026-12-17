import hashlib
import os
from typing import ClassVar


class KeyStore:
    is_init: bool = False
    keys: ClassVar[list[str]] = []

    def __init__(self, key_pattern: str) -> None:
        keys = [
            os.getenv(key)
            for key in os.environ
            if key.startswith(key_pattern)
            if os.getenv(key)
        ]
        keys = [x for x in keys if x]

        for key in keys:
            if not key or key == "":
                continue

            digest = hashlib.sha256(
                key.encode("utf-8"), usedforsecurity=True
            ).hexdigest()
            self.keys.append(digest)

        self.is_init = True

    def exists(self, api_key: str) -> bool:
        if not self.is_init:
            return False

        k = hashlib.sha256(api_key.encode("utf-8"), usedforsecurity=True).hexdigest()

        return any(k == key for key in self.keys)


def get_default_api_key_pattern() -> str:
    return "API_KEY_"
