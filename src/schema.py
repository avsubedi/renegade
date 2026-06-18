from pydantic import BaseModel, Field
from typing import List

class LineItem(BaseModel):
    description: str = Field(..., description="The name or description of the item purchased.")
    quantity: int = Field(..., description="The quantity of the item.")
    unit_price: float = Field(..., description="The price per single unit.")

class InvoiceSchema(BaseModel):
    """Schema for extracting key fields from an inbound invoice document."""
    # 3 Dates (Requirement: "a few dates")
    invoice_date: str = Field(..., description="The date the invoice was issued (YYYY-MM-DD format if possible).")
    due_date: str = Field(..., description="The payment due date.")
    delivery_date: str = Field(..., description="The date goods or services were delivered.")
    
    # 2 Numeric Amounts (Requirement: "two numeric amounts")
    subtotal: float = Field(..., description="The total amount before taxes or discounts.")
    total_amount_due: float = Field(..., description="The final total amount due for payment.")
    
    # Text Fields
    vendor_name: str = Field(..., description="The company selling the goods or services.")
    invoice_id: str = Field(..., description="The unique invoice number or identifier.")
    
    # 1 List Field (Requirement: "one list field")
    items: List[LineItem] = Field(..., description="The list of individual line items in the invoice.")