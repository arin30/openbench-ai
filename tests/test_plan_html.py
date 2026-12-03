import json

import pytest

from openbench.cli import main
from openbench.reporting_v050 import render_plan


@pytest.mark.parametrize("direction", [["--difference", "0.1"], ["--items", "200", "--baseline-accuracy", "0.7"]])
def test_plan_html_contains_json_numbers_and_no_scripts(tmp_path, capsys, direction):
    args = ["plan", "--discordance", "0.2", *direction]
    assert main([*args, "--format", "json"]) == 0
    expected = json.loads(capsys.readouterr().out)
    path = tmp_path / "plan.html"
    assert main([*args, "--format", "html", "--output", str(path)]) == 0
    page = path.read_text(encoding="utf-8")
    assert "<script" not in page.lower()
    assert "sample-size plan" in page
    key = "items_needed" if "--difference" in direction else "items"
    assert str(expected[key]) in page
    assert "approximate" in page


def test_plan_html_escapes_values():
    page = render_plan({"assumption": "<script>alert('x')</script>", "items": 100}, "html")
    assert "<script" not in page
    assert "&lt;script&gt;" in page
