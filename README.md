# ai-sales-quotation-automator
Automated AI sales enquiry parser, SQL inventory checker and Excel quotation generator built with python, SQLite, and Gemini API.
# AI Sales Enquiry & Automated Quotation System

An end-to-end Python automation pipeline built to eliminate manual sales enquiry processing, inventory checking, and quotation preparation for SMEs.

## How It Works
1. Unstructured Text Extraction: Uses the Google Gemini API (gemini-3.5-flash-lite) with Pydantic JSON Structured Outputs to parse messy incoming customer enquiries into clean, validated product names and quantities.
2. Deterministic SQL Inventory Lookup: Queries a live relational SQLite database (inventory.db) to check real-time stock availability, flag partial stock shortages, and retrieve exact unit prices.
3. Automated Excel Quotation: Uses pandas and openpyxl to calculate line totals and generate a ready-to-send .xlsx quotation report in seconds.

## Tech Stack
* Language: Python 3
* AI / LLM: Google GenAI SDK (gemini-3.5-flash-lite, Structured Outputs)
* Database: SQLite / SQL
* Data & Reporting: Pandas, OpenPyXL, Pydantic

## Live Output Proof
* Terminal extraction & SQL lookup log (proof_terminal.png)
* Automated Excel quotation output (Quote_Rajesh_from_Apex_Builders.xlsx)
