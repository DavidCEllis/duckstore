import os
import json
from pathlib import Path

from ducktools.classbuilder.prefab import Prefab, attribute
from .class_customise import as_config_maker


SECRETS_FILE = (Path(__file__).parents[2] / ".secrets").resolve()
DB_NAME = "duckstore.db"
STORE_NAME = "store"


class ConfigBase(Prefab):
    def __init_subclass__(cls):
        super().__init_subclass__()
        cls.as_config = as_config_maker


class Config(ConfigBase):
    store_path: Path
    secret_key: str = attribute(default=None)  # type: ignore  # conversion happens in post_init
    store_name: str = STORE_NAME
    db_name: str = DB_NAME
    max_content_length: int = 100 * 1024**2
    wtf_csrf_enabled: bool = True
    prettify: bool = True

    def __prefab_post_init__(self, secret_key: str | None) -> None:
        if secret_key is None:
            key = os.environ.get("DUCKSTORE_SECRET_KEY")
            if key:
                self.secret_key = key
            else:
                _secrets = json.loads(SECRETS_FILE.read_text())
                self.secret_key = _secrets["SECRET_KEY"]
        else:
            self.secret_key = secret_key
