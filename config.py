import json
import os
from typing import Any
from pydantic import BaseModel, PrivateAttr


config_path = os.path.expanduser('~/storage-api.json')


class Config(BaseModel):
    s3_url: str = 'localhost:9000'
    auth_api_url: str = 'http://localhost:8080'
    index_api_url: str = 'http://localhost:8010'
    s3_access_key: str = 'admin'
    s3_secret_key: str = 'password'
    debug_mode: bool = True
    db_host: str = 'db.eco.example.ru'
    db_name: str = 'main'
    db_user: str = 'root'
    db_password: str = 'root'
    opensearch_host: str = 'elastic-1.eco.example.ru'
    opensearch_port: int = 9200
    opensearch_collections_index: str = 'collections'
    opensearch_files_index: str = 'collections-files'
    opensearch_user: str = 'admin'
    opensearch_password: str = 'OTFiZDkwMGRiOWQw1!'
    client_cert_path: str = ''
    client_private_key_path: str = ''


class ConfigManager(Config):
    _is_loaded: bool = PrivateAttr(default=False)

    @property
    def is_loaded(self) -> bool:
        return self._is_loaded

    def __init__(self, config_path: str | None = config_path, **data: Any) -> None:
        if config_path is None:
            super().__init__(**data)
            return

        loaded: dict[str, Any] | None = None
        try:
            with open(config_path, 'r') as file:
                loaded = json.load(file)
            print(f"Config loaded from: {config_path}")
        except FileNotFoundError:
            super().__init__(**data)
            self._save_config(config_path)
            self._is_loaded = True
            print(f"Config file not found at {config_path}, created new file")
            return
        except json.JSONDecodeError as e:
            super().__init__(**data)
            print(f"Invalid JSON in config file at {config_path}: {e}")
            return

        if loaded:
            # Дополняем недостающие поля значениями по умолчанию
            defaults = Config().model_dump()
            missing = [k for k, v in defaults.items(
            ) if k not in loaded or loaded[k] is None]
            if missing:
                print(
                    f"Missing required fields from config: {', '.join(missing)}")
                print("Added missing fields with default values")
                for k in missing:
                    loaded[k] = defaults[k]

            super().__init__(**loaded)
            self._is_loaded = True

            if missing:
                self._save_config(config_path)

    def _save_config(self, config_path: str) -> None:
        try:
            with open(config_path, 'w') as file:
                file.write(self.model_dump_json(indent=4))
            print(f"Config file updated at: {config_path}")
        except Exception as e:
            print(f"Warning: Could not save config to file: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        return getattr(self, key, default)


config = ConfigManager()
default_config = ConfigManager(None)
