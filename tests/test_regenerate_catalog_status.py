"""Regression tests for CR lifecycle status parsing in the catalog index generator."""

from scripts.regenerate_catalog import CLOSED_CR_STATUSES, _cr_status_token


def test_yaml_frontmatter_status_is_read_before_markdown_body():
    head = """---
cr: CR-DEA-BC-06
status: superseded
---
# CR title

**Status**: Proposed
"""
    token = _cr_status_token(head)
    assert token == "Superseded"
    assert token in CLOSED_CR_STATUSES


def test_bold_markdown_status_remains_supported():
    assert _cr_status_token("# CR title\n\n**Status**: Landed (this PR)") == "Landed"


def test_table_status_remains_supported():
    assert _cr_status_token("# CR title\n| **Status** | Accepted |") == "Accepted"


def test_proposed_frontmatter_status_remains_open():
    assert _cr_status_token("---\nstatus: proposed\n---") == "Proposed"
