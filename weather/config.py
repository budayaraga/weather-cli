import json
from pathlib import Path

CONFIG_FILE = Path.home() / ".weathercli" / "config.json"

class Config:
    def __init__(self):
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        if CONFIG_FILE.exists():
            self._data = json.loads(CONFIG_FILE.read_text())
        else:
            self._data = {}

    def get(self, key, default=None):
        return self._data.get(key, default)

    def set(self, key, value):
        self._data[key] = value
        CONFIG_FILE.write_text(json.dumps(self._data, indent=2))

    def get_default(self):
        return self._data.get("default_city")
