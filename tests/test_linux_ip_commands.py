"""Regression test for Linux ip command lookup."""

from textfsm.clitable import CliTable

from ntc_templates.parse import _get_template_dir


def test_ip_route_abbreviation():
    """Keep the ip r abbreviation distinct from the ip rule command."""
    index = CliTable("index", _get_template_dir()).index
    route = index.GetRowMatch({"Platform": "linux", "Command": "ip route show"})
    assert route
    assert index.GetRowMatch({"Platform": "linux", "Command": "ip r"}) == route
    assert index.GetRowMatch({"Platform": "linux", "Command": "ip rule"}) != route
