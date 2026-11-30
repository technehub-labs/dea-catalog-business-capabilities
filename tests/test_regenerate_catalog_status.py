"""Regression tests for CR lifecycle status parsing in the catalog index generator."""

from scripts.regenerate_catalog import CLOSED_CR_STATUSES, _cr_status_token


def test_yaml_frontmatter_status_is_fallback_when_markdown_is_absent():
    head = """---
cr: CR-DEA-BC-06
status: superseded
---
# CR title"""
    token = _cr_status_token(head)
    assert token == "Superseded"
    assert token in CLOSED_CR_STATUSES


def test_markdown_status_overrides_stale_proposal_frontmatter():
    head = """---
cr: CR-DEA-BC-05
status: proposed
---
# CR title

**Status**: Landed (PR #39)
"""
    assert _cr_status_token(head) == "Landed"


def test_bold_markdown_status_remains_supported():
    assert _cr_status_token("# CR title\n\n**Status**: Landed (this PR)") == "Landed"


def test_table_status_remains_supported():
    assert _cr_status_token("# CR title\n| **Status** | Accepted |") == "Accepted"


def test_proposed_frontmatter_status_remains_open():
    assert _cr_status_token("---\nstatus: proposed\n---") == "proposed"
