import pytest
from attendence1 import eligibility

def test_eligible():
    assert eligibility(100, 80) == 80.0

def test_not_eligible():
    assert eligibility(100, 60) == 60.0
