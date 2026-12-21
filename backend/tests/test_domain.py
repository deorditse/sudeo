import importlib

import pytest


def domain():
    try:
        return importlib.import_module("sudeo_backend.modules.enquiries.domain.enquiry")
    except ModuleNotFoundError:
        pytest.fail("Enquiry domain is not implemented")


def test_minimum_enquiry_is_a_valid_domain_value(payload):
    enquiry = domain().Enquiry.from_mapping(payload)
    assert enquiry.name == "Synthetic QA"
    assert enquiry.contact == "qa@example.invalid"
    assert enquiry.service == "crm"
    assert enquiry.to_mapping() == payload


@pytest.mark.parametrize(
    "field,value",
    [
        ("name", "x"),
        ("name", "x" * 101),
        ("name", "QA\r\nInjected"),
        ("contact", "not-a-contact"),
        ("contact", "qa@example.invalid\r\nBcc: other@example.invalid"),
        ("contact", "+123"),
        ("task", "too short"),
        ("task", "x" * 4001),
        ("service", "unknown"),
        ("page", "https://example.invalid/path"),
        ("page", "/contacts?contact=hidden"),
        ("submittedAt", "not-a-date"),
        ("submittedAt", "2026-12-20T00:00:00"),
        ("utm", {"unapproved": "value"}),
        ("recipient", "other@example.invalid"),
    ],
)
def test_invalid_public_input_is_rejected_without_values_in_errors(payload, field, value):
    payload[field] = value
    module = domain()
    with pytest.raises(module.InvalidEnquiry) as error:
        module.Enquiry.from_mapping(payload)
    assert str(value) not in str(error.value)


@pytest.mark.parametrize("contact", ["@sample_user", "+7 (999) 123-45-67", "qa@example.invalid"])
def test_single_contact_and_optional_service_are_supported(payload, contact):
    payload["contact"] = contact
    payload.pop("service")
    assert domain().Enquiry.from_mapping(payload).service == ""
