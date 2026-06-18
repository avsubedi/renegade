import pytest
from src.extractor import extract_invoice_data
from src.schema import InvoiceSchema

def test_happy_path_schema_conformance():
    """Validates that a normal string converts perfectly into our 8-field target format."""
    sample_text = "Standard Invoice Content from CloudScale"
    extracted_json, action, trace = extract_invoice_data(sample_text)
    
    assert action == "AUTOMATED_EXTRACTION_SUCCESS"
    # Ensure it parses successfully back into the required structure
    validated_obj = InvoiceSchema(extracted_json)
    assert validated_obj.subtotal == 1200.00
    assert len(validated_obj.items) == 2

def test_malformed_edge_case_handling():
    """Confirms that the fallback engine intercepts failures gracefully without crashing."""
    broken_text = "This text contains MALFORMED data elements"
    extracted_json, action, trace = extract_invoice_data(broken_text)
    
    assert action == "HUMAN_REVIEW_REQUIRED"
    assert extracted_json["invoice_id"] == "ERROR_REJECTED"