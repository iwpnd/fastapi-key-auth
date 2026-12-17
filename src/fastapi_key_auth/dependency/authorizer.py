from fastapi import Header, HTTPException

from ..utils import KeyStore, get_default_api_key_pattern


class AuthorizerDependency:
    key_pattern: str
    key_store: KeyStore

    def __init__(self, key_pattern: str = get_default_api_key_pattern()) -> None:
        self.key_pattern = key_pattern
        self.key_store = KeyStore(self.key_pattern)

    def __call__(self, x_api_key: str | None = Header(...)) -> str | None:
        if not x_api_key:
            raise HTTPException(status_code=401, detail="unauthorized")

        if not self.key_store.exists(x_api_key):
            raise HTTPException(status_code=401, detail="unauthorized")

        return None
