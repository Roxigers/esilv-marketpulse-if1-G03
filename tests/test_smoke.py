import importlib

import pytest


@pytest.mark.parametrize("package", ["data", "analytics", "app"])
def test_package_is_importable(package):
    assert importlib.import_module(package)
