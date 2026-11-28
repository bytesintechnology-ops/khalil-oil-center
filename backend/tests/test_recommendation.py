"""Recommendation engine unit tests. No external API calls."""
import pytest
from app.services.recommendation_engine import (
    _parse_api_rank, _api_matches, _acea_matches,
    _oem_matches, _viscosity_matches,
)
from app.models import LubricantProductApproval


def test_api_rank_sp_greater_than_sn():
    assert _parse_api_rank("SP") > _parse_api_rank("SN")


def test_api_rank_sn_greater_than_sl():
    assert _parse_api_rank("SN") > _parse_api_rank("SL")


def test_api_rank_sp_sn_slash_ranks_as_sp():
    assert _parse_api_rank("SN/SP") == _parse_api_rank("SP")


def test_api_matches_product_sp_requires_sn():
    assert _api_matches("SP", "SN") is True


def test_api_matches_product_sn_fails_sp_requirement():
    assert _api_matches("SN", "SP") is False


def test_api_matches_no_requirement():
    assert _api_matches("SN", None) is True


def test_acea_exact_match_passes():
    assert _acea_matches("A3/B4", "A3/B4") is True


def test_acea_product_has_required_class():
    assert _acea_matches("C3/C5", "C5") is True


def test_acea_mismatch_fails():
    assert _acea_matches("A3/B4", "C5") is False


def test_acea_no_requirement_passes():
    assert _acea_matches("A3/B4", None) is True


def test_acea_product_none_fails_when_required():
    assert _acea_matches(None, "C5") is False


def test_oem_approval_match_by_substring():
    approval = LubricantProductApproval()
    approval.approval_code = "MB 229.5"
    approval.evidence_url = "https://example.com"
    assert _oem_matches([approval], "MB 229.5") is True


def test_oem_approval_partial_substring():
    approval = LubricantProductApproval()
    approval.approval_code = "MB 229.5 / MB 229.51"
    approval.evidence_url = "https://example.com"
    assert _oem_matches([approval], "MB 229.5") is True


def test_oem_no_matching_approval_filtered_out():
    approval = LubricantProductApproval()
    approval.approval_code = "VW 502 00"
    approval.evidence_url = "https://example.com"
    assert _oem_matches([approval], "MB 229.5") is False


def test_oem_no_requirement_always_passes():
    assert _oem_matches([], None) is True


def test_viscosity_exact_match():
    assert _viscosity_matches("5W-30", "5W-30") is True


def test_viscosity_mismatch():
    assert _viscosity_matches("5W-40", "5W-30") is False


def test_viscosity_product_missing_excluded():
    assert _viscosity_matches(None, "5W-30") is False


def test_viscosity_no_requirement():
    assert _viscosity_matches(None, None) is True


def test_viscosity_alternative_accepted():
    assert _viscosity_matches("5W-40", "5W-30/5W-40") is True
