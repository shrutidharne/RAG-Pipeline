# # api_server.py
# from fastapi import FastAPI
# from pydantic import BaseModel
# from typing import List
# import pdfplumber
# from transformers import RagTokenizer, RagRetriever, RagSequenceForGeneration

# # --- FastAPI app ---
# app = FastAPI()

# # --- Request schema ---
# class QueryRequest(BaseModel):
#     documents: str        # URL or local path to PDF
#     questions: List[str]

# # --- Initialize RAG model and tokenizer ---
# tokenizer = RagTokenizer.from_pretrained("facebook/rag-sequence-nq")
# retriever = RagRetriever.from_pretrained("facebook/rag-sequence-nq", index_name="exact", use_dummy_dataset=True)
# model = RagSequenceForGeneration.from_pretrained("facebook/rag-sequence-nq", retriever=retriever)

# # --- Helper function to extract text from PDF ---
# def extract_text_from_pdf(pdf_url: str) -> str:
#     text = ""
#     with pdfplumber.open(pdf_url) as pdf:
#         for page in pdf.pages:
#             text += page.extract_text() + "\n"
#     return text

# # --- API endpoint ---
# @app.post("/api/v1/query")
# def query_policy(request: QueryRequest):
#     pdf_text = extract_text_from_pdf(request.documents)
#     results = {}

#     for question in request.questions:
#         # Tokenize input
#         inputs = tokenizer(question, pdf_text, return_tensors="pt")
#         # Generate answer
#         outputs = model.generate(**inputs)
#         answer = tokenizer.batch_decode(outputs, skip_special_tokens=True)[0]
#         results[question] = answer

#     return {"answers": results}
# api_server.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import pdfplumber
from transformers import RagTokenizer, RagRetriever, RagSequenceForGeneration

# --- FastAPI app ---
app = FastAPI()

# --- Request schema ---
class QueryRequest(BaseModel):
    documents: str        # URL or local path to PDF
    questions: List[str]

# --- Initialize RAG model and tokenizer ---
tokenizer = RagTokenizer.from_pretrained("facebook/rag-sequence-nq")
retriever = RagRetriever.from_pretrained("facebook/rag-sequence-nq", index_name="exact", use_dummy_dataset=True)
model = RagSequenceForGeneration.from_pretrained("facebook/rag-sequence-nq", retriever=retriever)

# --- Helper function to extract text from PDF ---
def extract_text_from_pdf(pdf_url: str) -> str:
    text = ""
    with pdfplumber.open(pdf_url) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

# --- API endpoint ---
@app.post("/api/v1/query")
def query_policy(request: QueryRequest):
    pdf_text = extract_text_from_pdf(request.documents)
    results = {}

    for question in request.questions:
        # Tokenize input
        inputs = tokenizer(question, pdf_text, return_tensors="pt")
        # Generate answer
        outputs = model.generate(**inputs)
        answer = tokenizer.batch_decode(outputs, skip_special_tokens=True)[0]
        results[question] = answer

    return {"answers": results}
