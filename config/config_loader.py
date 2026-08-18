

import json
import os

# Path to config.json at the project root (one level above /config)
_CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "config.json"
)

_cached_config = None


def load_config():
    """
    Loads config.json once and caches it in memory.
    Returns a dictionary with all configuration values.
    """
    global _cached_config
    if _cached_config is None:
        with open(_CONFIG_PATH, "r", encoding="utf-8") as f:
            _cached_config = json.load(f)
        project_root = os.path.dirname(_CONFIG_PATH)
        log_dir = os.path.dirname(os.path.join(project_root, _cached_config["log_file"]))
        data_dir = os.path.dirname(os.path.join(project_root, _cached_config["stats_file"]))
        os.makedirs(log_dir, exist_ok=True)
        os.makedirs(data_dir, exist_ok=True)

    return _cached_config


def get_project_root():
    return os.path.dirname(_CONFIG_PATH)


if __name__ == "__main__":
    cfg = load_config()
    print("Loaded configuration:")
    print(json.dumps(cfg, indent=2, ensure_ascii=False))