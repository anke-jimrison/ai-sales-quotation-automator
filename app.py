import json
import sqlite3
import pandas as pd
from datetime import datetime
from pydantic import BaseModel, Field
from google import genai

# Paste your Gemini API key inside the quotes below:
client = genai.Client(api_key="GEMINI API KEY")

class OrderItem(BaseModel):
    product_name: str = Field(description="Closest matching product: 'TMT Steel Bar 12mm', 'Cement Bag 50kg', 'Binding Wire Roll', or 'Safety Helmet'")
    quantity: int = Field(description="Requested quantity as an integer")

class CustomerEnquiry(BaseModel):
    customer_name: str
    items: list[OrderItem]

def process_sales_enquiry(raw_message: str):
    print(f"\nIncoming Enquiry:\n'{raw_message}'\n")
    
    prompt = f"""
    Extract the customer name and requested items from this sales enquiry. 
    Map items strictly to available catalog names: 
    ['TMT Steel Bar 12mm', 'Cement Bag 50kg', 'Binding Wire Roll', 'Safety Helmet'].
    Enquiry: {raw_message}
    """
    
    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': CustomerEnquiry,
        },
    )
    
    extracted_data = json.loads(response.text)
    
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    quote_records = []
    grand_total = 0.0
    
    for item in extracted_data['items']:
        cursor.execute("SELECT stock_qty, unit_price FROM products WHERE item_name = ?", (item['product_name'],))
        row = cursor.fetchone()
        
        if row:
            stock, price = row
            status = "In Stock" if stock >= item['quantity'] else f"Partial Stock ({stock} available)"
            total = item['quantity'] * price
            grand_total += total
            
            quote_records.append({
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Customer": extracted_data['customer_name'],
                "Product": item['product_name'],
                "Requested_Qty": item['quantity'],
                "Available_Stock": stock,
                "Status": status,
                "Unit_Price_INR": price,
                "Line_Total_INR": total
            })
            
    conn.close()
    
    df = pd.DataFrame(quote_records)
    filename = f"Quote_{extracted_data['customer_name'].replace(' ', '_')}.xlsx"
    df.to_excel(filename, index=False)
    
    print("Automated SQL Lookup & Quote Generated:")
    print(df.to_string(index=False))
    print(f"\nGrand Total: INR {grand_total:,.2f}")
    print(f"Saved Excel Quotation: {filename}")

sample_enquiry = "hello, this is Rajesh from Apex builders. Can you send me a quote for 40 steel bars and around 25 bags of cement? Need it urgently."
process_sales_enquiry(sample_enquiry)
