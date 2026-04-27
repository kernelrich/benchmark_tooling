from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

import json
import os

try:
    import yaml
except ImportError:  # optional dependency
    yaml = None


@dataclass
class DatasetConfig:
    name: str
    source: str
    manifest: Optional[str] = None
    cache_dir: Optional[str] = None
    format: Optional[str] = None
    version: Optional[str] = None
    required: bool = True


@dataclass
class AppConfig:
    datasets: dict[str, DatasetConfig]


def _load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_config(path: str | Path) -> AppConfig:
    path = Path(path)
    raw: dict[str, Any]

    if path.suffix in {".yaml", ".yml"}:
        if yaml is None:
            raise RuntimeError("PyYAML is required to load YAML configs")
        raw = yaml.safe_load(_load_text(path))
    elif path.suffix == ".json":
        raw = json.loads(_load_text(path))
    else:
        raise ValueError(f"Unsupported config format: {path.suffix}")

    datasets: dict[str, DatasetConfig] = {}
    for key, value in raw.get("datasets", {}).items():
        datasets[key] = DatasetConfig(
            name=value.get("name", key),
            source=value["source"],
            manifest=value.get("manifest"),
            cache_dir=value.get("cache_dir"),
            format=value.get("format"),
            version=value.get("version"),
            required=value.get("required", True),
        )

    return AppConfig(datasets=datasets)


def resolve_dataset_uri(cfg: DatasetConfig) -> str:
    return os.path.expandvars(cfg.source)


def get_local_cache_path(cfg: DatasetConfig) -> Path:
    cache_root = Path(os.path.expandvars(cfg.cache_dir or "~/.cache/benchmark_tooling")).expanduser()
    return cache_root / (cfg.name + (f"-{cfg.version}" if cfg.version else ""))

