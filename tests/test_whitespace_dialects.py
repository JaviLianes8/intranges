"""Whitespace belongs to the literal delimiter or to surrounding padding."""

from __future__ import annotations

import pytest

from intranges import Dialect, RangeSyntaxError, parse


@pytest.mark.parametrize("separator", [" ", "\t", " \t", "\t ", "\u2003", " -> "])
def test_whitespace_range_separators_allow_padding(separator: str) -> None:
    dialect = Dialect(range_sep=separator, list_sep=";", stride=" by")
    assert parse(f"1 \u2003{separator} \t4;5", dialect=dialect) == [1, 2, 3, 4, 5]
    assert parse(f"0{separator}6 \t by 2", dialect=dialect) == [0, 2, 4, 6]


def test_whitespace_range_can_have_open_end_before_stride() -> None:
    dialect = Dialect(range_sep=" ", stride=":")
    assert parse("1 \t :2", upper=8, dialect=dialect) == [1, 3, 5, 7]
    tabs = Dialect(range_sep=" ", stride="\t")
    assert parse("1 \t 2", upper=8, dialect=tabs) == [1, 2]
    assert parse("1 5\t2", upper=8, dialect=tabs) == [1, 3, 5]


@pytest.mark.timeout(3)
def test_whitespace_delimiters_reject_bad_bounds_without_searching_every_split() -> None:
    for range_sep, stride in [(" ", ":"), (" -", "\t"), ("-", "\t")]:
        dialect = Dialect(range_sep=range_sep, stride=stride)
        with pytest.raises(RangeSyntaxError, match="invalid range token"):
            parse("1" + " " * 40000 + "bad", dialect=dialect)
        with pytest.raises(RangeSyntaxError, match="invalid range token"):
            parse("1" + range_sep + " " * 40000 + "bad", dialect=dialect)
