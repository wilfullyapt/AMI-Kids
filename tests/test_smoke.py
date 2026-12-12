from ami_kids import __version__
from ami_kids.experience import default_enabled_headspaces, sku_id


def test_version_semver_shape() -> None:
    parts = __version__.split(".")
    assert len(parts) >= 2
    assert all(p.isdigit() for p in parts[:2])


def test_sku_and_headspaces() -> None:
    assert sku_id() == "ami-kids"
    hs = default_enabled_headspaces()
    assert hs == ["corespace", "teacher", "neighbors", "keeper"]
    assert "builder" not in hs
    assert "ward" not in hs
