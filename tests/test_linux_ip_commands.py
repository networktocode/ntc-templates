"""Check Linux ip command lookup against the existing show fixtures."""

from pathlib import Path

import pytest

from ntc_templates.parse import ParsingException, parse_output


@pytest.mark.parametrize("name", ["address", "link", "route", "vrf"])
def test_ip_defaults_to_show(name):
    """Without an action, full and abbreviated object names display the same table."""
    folder = f"ip_{name}_show"
    data = (Path(__file__).parent / "linux" / folder / f"linux_{folder}.raw").read_text(encoding="utf-8")
    expected = parse_output(platform="linux", command=f"ip {name} show", data=data)
    assert expected
    for length in range(1, len(name) + 1):
        command = f"ip {name[:length]}"
        assert parse_output(platform="linux", command=command, data=data) == expected, command


@pytest.mark.parametrize("command", ["ip addrlabel", "ip l2tp", "ip rule", "ip vrfs"])
def test_ip_requires_a_complete_object_token(command):
    """An abbreviated name must not match the start of a different object."""
    with pytest.raises(ParsingException):
        parse_output(platform="linux", command=command, data="")
