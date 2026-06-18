import streamlit as st
import os
from extractor import extract_invoice_data

st.set_page_config(page_title="ABC Co. Document Intelligence Platform", layout="wide")

st.title("📄 SDE1 Document Extraction Module")
st.write("Extract structural JSON schemas cleanly from raw inbound documents.")
# Define sample paths
DATA_DIR = os.path.join(os.path.dirname(__file__), '../data')
happy_path_file = os.path.join(DATA_DIR, 'happy_path_invoice.txt')
edge_case_file = os.path.join(DATA_DIR, 'edge_case_noisy_invoice.txt')

st.subheader("Step 1: Choose or Supply Input Document") 

# Quick sample buttons
col1, col2 = st.columns(2)
selected_text = ""

with col1:
    if st.button("📂 Load Happy Path Sample"):
        with open(happy_path_file, 'r') as f:
            selected_text = f.read()

with col2:
    if st.button("⚠️ Load Tricky / Edge Case Sample"):
        with open(edge_case_file, 'r') as f:
            selected_text = f.read()

# Input box
document_input = st.text_area("Document Content to Parse:", value=selected_text, height=200)
st.subheader("Step 2: Process System Output")

if st.button("🚀 Trigger AI Extraction Flow", type="primary"):
    if not document_input.strip():
        st.warning("Please input text or select a sample first.")
    else:
        # Run backend logic
        extracted_json, action_taken, execution_trace = extract_invoice_data(document_input)
        
        # Display Deliverables
        res_col, trace_col = st.columns(2)
        
        with res_col:
            st.success(f"Action Taken: {action_taken}")
            st.write("Structured Output:")
            st.json(extracted_json)
            
        with trace_col:
            st.info("System Execution Trace Log:")
            st.code(execution_trace, language="text")