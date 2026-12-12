"""SKU experience constants — keep aligned with EXPERIENCE.md."""

from __future__ import annotations

SKU_ID = "ami-kids"

# Child device: thin, capped, parent-paired. No builder/ward-admin/forge-train.
DEFAULT_ENABLED_HEADSPACES: tuple[str, ...] = (
    "corespace",
    "teacher",
    "neighbors",
    "keeper",
)


def sku_id() -> str:
    return SKU_ID


def default_enabled_headspaces() -> list[str]:
    return list(DEFAULT_ENABLED_HEADSPACES)
