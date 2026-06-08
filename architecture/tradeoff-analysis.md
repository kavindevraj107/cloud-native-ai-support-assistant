# Architecture Tradeoff Analysis

## Project Context

The Cloud-Native AI Support Assistant helps users upload support documents and ask natural-language questions. The system retrieves relevant document chunks and returns grounded answers with source references.

The current version runs locally using Streamlit, Python, ChromaDB, and sentence-transformers. The planned AWS version will use Amazon S3, AWS Lambda, Amazon API Gateway, DynamoDB, CloudWatch, and Amazon Bedrock Knowledge Bases.

---

## Local MVP vs AWS Cloud Version

### Local MVP

The local MVP uses local file storage and ChromaDB to prove the core RAG workflow.

**Benefits**
- Fast to build and test
- No cloud cost
- Simple debugging
- Good for validating document upload, chunking, retrieval, and source citations

**Limitations**
- Not scalable for multiple users
- Local files are not durable cloud storage
- No production authentication
- No centralized monitoring
- Not suitable for real customer workloads

### AWS Cloud Version

The AWS version will move storage, compute, monitoring, and APIs into managed cloud services.

**Benefits**
- More scalable
- More secure
- Easier to monitor
- Better suited for customer-facing workloads
- Demonstrates cloud architecture principles

**Tradeoff**
- More setup complexity
- Requires IAM, billing awareness, service configuration, and deployment automation

---

## S3 vs Local File Storage

The local MVP stores uploaded documents in a local folder. The AWS version will store documents in Amazon S3.

### Why S3

Amazon S3 is a better fit for document storage because uploaded files are objects, not relational data. S3 also supports encryption, lifecycle policies, access controls, and durable storage.

### Tradeoff

Local storage is easier for early development, but S3 is better for production-style architecture.

---

## Lambda vs EC2

The AWS version will use AWS Lambda instead of EC2 for backend processing.

### Why Lambda

Lambda is a good fit because document upload and question-answering requests are event-driven. The app does not need always-on servers for the MVP workload.

### Benefits

- No server management
- Request-based scaling
- Pay-per-use model
- Good integration with API Gateway and S3

### Tradeoff

Lambda has runtime limits and cold starts. For very large files or long-running ML workloads, ECS, Batch, or containerized services may be better.

---

## DynamoDB vs Relational Database

The AWS version plans to use DynamoDB for query history and metadata.

### Why DynamoDB

The access pattern is simple:

- Get query history by user ID
- Sort queries by timestamp
- Store metadata such as document ID, question, response time, and status

This fits DynamoDB well.

### Tradeoff

DynamoDB is not ideal for complex joins or relational reporting. If the app required advanced analytics or relational queries, Amazon RDS or Redshift could be considered.

---

## Bedrock Knowledge Bases vs Custom Vector Store

The local MVP uses ChromaDB. The planned AWS version may use Amazon Bedrock Knowledge Bases.

### Why Bedrock Knowledge Bases

Bedrock Knowledge Bases can reduce operational complexity by providing managed retrieval workflows for RAG applications.

### Tradeoff

A managed service is easier to operate but may provide less control than a custom vector database. A custom vector database may be better if advanced retrieval tuning is required.

---

## API Gateway vs Direct Frontend Calls

The AWS version will use Amazon API Gateway as the API entry point.

### Why API Gateway

API Gateway provides a managed way to expose backend functionality securely. It can integrate with Lambda, support authentication, and provide request throttling.

### Tradeoff

API Gateway adds configuration complexity, but it creates a cleaner production-style architecture.

---

## Security Considerations

The planned AWS version will follow these principles:

- Keep S3 buckets private
- Block public access by default
- Use IAM least-privilege permissions
- Avoid hardcoded credentials
- Use environment variables for configuration
- Use Cognito or another auth layer for user access
- Use CloudWatch for logging and visibility

---

## Final Decision

The local MVP proves the core RAG workflow. The AWS version is the correct target architecture for a scalable, secure, and customer-facing solution.