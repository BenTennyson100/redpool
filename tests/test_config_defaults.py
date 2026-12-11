# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Asama Inc.

"""Repo-root redpool.yaml states the same values as the built-in defaults.

``redpool.yaml`` is loaded from the working directory by every quick-start command
and is copied into the Docker image, so a value that differs from ``_DEFAULTS``
silently replaces the default that the README documents (``proxy.metrics_port``
was 9201 in the file while the code, README, Dockerfile and compose said 9101).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterator, Tuple

import yaml

from redpool.config import _DEFAULTS

REPO_YAML = Path(__file__).resolve().parent.parent / "redpool.yaml"


def _leaves(tree: Dict[str, Any], prefix: str = "") -> Iterator[Tuple[str, Any]]:
    for key, value in tree.items():
        dotted = f"{prefix}{key}"
        if isinstance(value, dict):
            yield from _leaves(value, f"{dotted}.")
        else:
            yield dotted, value


def _lookup(tree: Dict[str, Any], dotted: str) -> Any:
    node: Any = tree
    for part in dotted.split("."):
        node = node[part]
    return node


def test_repo_yaml_matches_built_in_defaults() -> None:
    with open(REPO_YAML, encoding="utf-8") as fh:
        repo = yaml.safe_load(fh)
    mismatches = [
        f"{key}: redpool.yaml={value!r} default={_lookup(_DEFAULTS, key)!r}"
        for key, value in _leaves(repo)
        if value != _lookup(_DEFAULTS, key)
    ]
    assert not mismatches, (
        "redpool.yaml must match redpool/config.py _DEFAULTS:\n" + "\n".join(mismatches)
    )
