import yaml
from pathlib import Path


def load_config():
    config_path = Path("config/apps.yaml")

    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.safe_load(file) # generates a python corresponding file / changes yaml to python code

    if not isinstance(config, dict) or 'apps' not in config:
        raise ValueError('Invalid configuration Structure!')

    if not isinstance(config['apps'], list):
        raise ValueError('apps must be a list!')
    
    return config