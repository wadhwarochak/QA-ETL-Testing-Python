def test_framework_is_ready():
    assert True


def test_python_version():
    import sys

    assert sys.version_info.major == 3


def test_pandas_available():
    import pandas as pd

    assert pd.__version__ is not None


def test_pytest_available():
    import pytest

    assert pytest.__version__ is not None