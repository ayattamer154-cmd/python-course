from datetime import date
import pytest
from seasons import minutes_since_birth, parse_date


def test_parse_date_valid():
    assert parse_date("1999-01-01") == date(1999, 1, 1)


@pytest.mark.parametrize("bad", ["1999/01/01", "January 1, 1999", "2000-2-30", "abc"])
def test_parse_date_invalid(bad):
    with pytest.raises(ValueError):
        parse_date(bad)


def test_minutes_since_birth():
    assert minutes_since_birth(date(2000, 1, 1), date(2001, 1, 1)) == 527040