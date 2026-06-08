# Cloud-Native AI Support Assistant on AWS

## Overview

Cloud-Native AI Support Assistant is a document-based AI assistant that helps users ask questions from uploaded support documents, policies, FAQs, and knowledge-base files.

This project currently includes a local Retrieval-Augmented Generation MVP and is being extended into a cloud-native AWS serverless architecture.

The goal of this project is to demonstrate practical skills in cloud architecture, AI/ML, serverless design, document processing, source-grounded answers, and customer problem-solving.

---

## Business Problem

Customer support teams often spend time answering repeated questions from internal policies, product manuals, onboarding documents, and support knowledge bases.

This project solves that problem by allowing users to upload documents, ask natural-language questions, and receive grounded answers with source references.

---

## Current Version: Local RAG MVP

The current version runs locally and supports:

- Uploading TXT and PDF documents
- Extracting document text
- Splitting documents into searchable chunks
- Creating embeddings
- Storing chunks in a local vector database
- Asking natural-language questions
- Returning clean answers with source chunks
- Resetting the local vector index

---

## Tech Stack

| Area | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Document Processing | pypdf |
| Embeddings | sentence-transformers |
| Vector Database | ChromaDB |
| Local Runtime | Python virtual environment |
| Future Cloud Storage | Amazon S3 |
| Future API Layer | Amazon API Gateway |
| Future Compute | AWS Lambda |
| Future Auth | Amazon Cognito |
| Future Monitoring | Amazon CloudWatch |
| Future AI/RAG | Amazon Bedrock Knowledge Bases |

---

## Screenshots

### Home Screen

![Home Screen](screenshots/home_screen.png)

### Question Answering

![Refund Answer](screenshots/refund_answer.png)

### Source Citation

![Source Citation](screenshots/source_citation.png)

---

## How It Works

1. The user uploads a document.
2. The app extracts text from the document.
3. The text is split into smaller chunks.
4. Each chunk is converted into an embedding.
5. Chunks are stored in ChromaDB.
6. The user asks a question.
7. The app retrieves the most relevant document chunks.
8. A grounded answer is returned with source references.

---

## Example Questions

## Example Questions

- What is the refund policy?
- Is priority support available 24/7?
- How long are documents stored?