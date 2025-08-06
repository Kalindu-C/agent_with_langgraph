import yaml
from pathlib import Path
import os

def load_config() -> dict:
    config_path = Path(__file__).parent.parent / "config" / "config.yml"
    with open(config_path, "r") as file:
        config = yaml.safe_load(file)
        # print(config)
    return config