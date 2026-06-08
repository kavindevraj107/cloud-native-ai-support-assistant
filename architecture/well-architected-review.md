# AWS Well-Architected Review

## Project Overview

The Cloud-Native AI Support Assistant is a document-based AI assistant that allows users to upload support documents and ask natural-language questions. The system retrieves relevant document chunks and returns grounded answers with source references.

The current version is a local MVP built with Python, Streamlit, ChromaDB, and sentence-transformers. The planned AWS version will use S3, Lambda, API Gateway, DynamoDB, CloudWatch, Cognito, and Amazon Bedrock Knowledge Bases.

This review evaluates the planned AWS architecture using the AWS Well-Architected Framework pillars.

---

## 1. Operational Excellence

### Current State

The local MVP is organized into separate frontend, backend, core logic, cloud integration, architecture, screenshots, and sample document folders.

### Planned AWS Improvements

- Use infrastructure as code with AWS SAM or Terraform.
- Separate application logic from cloud infrastructure configuration.
- Add CloudWatch logs for Lambda functions.
- Track API errors, latency, and request volume.
- Add structured README documentation and deployment steps.

### Design Decision

The application separates core RAG logic from cloud storage code. This makes the system easier to test locally and easier to migrate to AWS.

---

## 2. Security

### Current State

The local MVP does not use production authentication. It stores files locally for development testing only.

### Planned AWS Improvements

- Store uploaded documents in private Amazon S3 buckets.
- Keep S3 Block Public Access enabled.
- Use IAM least-privilege roles for Lambda and S3 access.
- Use environment variables for configuration.
- Avoid hardcoded credentials.
- Add Amazon Cognito for user authentication.
- Encrypt uploaded documents at rest.
- Use presigned URLs for secure temporary upload/download access.

### Design Decision

The AWS-ready S3 module uses environment-based configuration and does not hardcode access keys. This supports safer deployment practices.

---

## 3. Reliability

### Current State

The local MVP works for single-user development and testing.

### Planned AWS Improvements

- Use S3 for durable object storage.
- Use Lambda for stateless backend processing.
- Use DynamoDB for query history and metadata.
- Use CloudWatch alarms for error visibility.
- Add retry handling for document upload and processing failures.

### Design Decision

The planned AWS version avoids storing important user documents only on a local machine. S3 provides a more reliable storage layer for uploaded documents.

---

## 4. Performance Efficiency

### Current State

The local MVP uses ChromaDB and sentence-transformers locally. This works for small documents and local testing.

### Planned AWS Improvements

- Use Lambda for request-driven backend scaling.
- Use API Gateway for managed API traffic.
- Use Bedrock Knowledge Bases for managed retrieval workflows.
- Optimize document chunk size and retrieval count.
- Track response latency in CloudWatch.

### Design Decision

The local app retrieves only the top relevant chunks instead of sending entire documents into the answer flow. This improves retrieval performance and reduces unnecessary processing.

---

## 5. Cost Optimization

### Current State

The local MVP has no cloud cost.

### Planned AWS Improvements

- Use serverless services to avoid paying for idle servers.
- Use S3 lifecycle policies for old documents.
- Use DynamoDB on-demand capacity for unpredictable workloads.
- Monitor usage with AWS Billing and CloudWatch metrics.
- Avoid Bedrock usage until core AWS services are tested.

### Design Decision

The first AWS version will use S3, Lambda, API Gateway, and DynamoDB before adding Bedrock. This reduces the risk of unexpected AI service costs.

---

## 6. Sustainability

### Current State

The local MVP runs only during development.

### Planned AWS Improvements

- Use serverless compute to reduce always-on infrastructure.
- Avoid overprovisioned EC2 instances.
- Store only necessary document and query metadata.
- Apply lifecycle policies to delete or archive old documents.

### Design Decision

The planned serverless design supports request-based execution instead of always-on compute.

---

## Summary

The current local MVP validates the core RAG workflow: document upload, text extraction, chunking, vector search, clean answers, and source citations.

The planned AWS version improves the architecture across security, reliability, scalability, monitoring, and cost control by using managed AWS services such as S3, Lambda, API Gateway, DynamoDB, CloudWatch, Cognito, and Bedrock Knowledge Bases.