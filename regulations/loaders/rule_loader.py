import json
import os
from django.conf import settings

class RuleLoader:
    def __init__(self, country_code='FR', version='v2'):
        self.country_code = country_code
        self.version = version
        self.rules = None

    def load_rules(self):
        if self.rules:
            return self.rules

        # Assuming data is stored in the app's data directory
        base_dir = settings.BASE_DIR
        file_path = os.path.join(base_dir, 'regulations', 'data', f'france_{self.version}.json')

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.rules = data.get('contributions', [])
                return self.rules
        except FileNotFoundError:
            print(f"Rules file not found at {file_path}")
            return []
        except json.JSONDecodeError:
            print(f"Error decoding JSON rules at {file_path}")
            return []
