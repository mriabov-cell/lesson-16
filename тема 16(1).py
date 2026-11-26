import json

class StandardConfigLoader:
    def __init__(self, config_path: str):
        with open(config_path, "r", encoding="utf-8") as f:
            self.params = json.load(f)

    def get_param(self, key: str, default=None):
        return self.params.get(key, default)

config = StandardConfigLoader("library_settings.json")
loan_days = config.get_param("max_loan_days", 14)
fine_rate = config.get_param("daily_fine_uah", 100)