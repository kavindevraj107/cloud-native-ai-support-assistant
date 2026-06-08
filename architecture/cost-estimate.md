# Cost Estimate

## Project Overview

The Cloud-Native AI Support Assistant is currently a local MVP with no AWS cost. The planned AWS version will use a serverless architecture to keep costs low and avoid always-on infrastructure.

Planned AWS services:

- Amazon S3 for document storage
- AWS Lambda for backend processing
- Amazon API Gateway for API requests
- Amazon DynamoDB for query history
- Amazon CloudWatch for logs and monitoring
- Amazon Cognito for authentication
- Amazon Bedrock Knowledge Bases as a future enhancement

---

## Cost Strategy

The project is designed to start with low-cost AWS services before adding AI services that may increase cost.

The first AWS version will focus on:

- S3
- Lambda
- API Gateway
- DynamoDB
- CloudWatch

Amazon Bedrock will be added later only after the core cloud architecture is working.

---

## Estimated Usage Assumptions

For an early-stage demo version:

| Metric | Estimate |
|---|---:|
| Uploaded documents | 100 documents/month |
| Average document size | 1 MB |
| Total S3 storage | 100 MB/month |
| Questions asked | 1,000/month |
| Lambda executions | 1,000/month |
| API Gateway requests | 1,000/month |
| DynamoDB writes | 1,000/month |
| DynamoDB reads | 1,000/month |
| CloudWatch logs | Low volume |

---

## Service-Level Cost Considerations

### Amazon S3

S3 will store uploaded user documents.

Cost drivers:

- Storage size
- Number of PUT requests
- Number of GET requests
- Data transfer

For the demo version, S3 cost should be very low because document volume is small.

---

### AWS Lambda

Lambda will process upload and question-answering requests.

Cost drivers:

- Number of invocations
- Memory size
- Execution duration

For the demo version, Lambda should remain low cost because requests are small and event-driven.

---

### Amazon API Gateway

API Gateway will expose backend endpoints such as:

- Upload document
- Ask question
- Get query history

Cost drivers:

- Number of API requests
- Data transfer

For the demo version, request volume is expected to be low.

---

### Amazon DynamoDB

DynamoDB will store query history and metadata.

Example fields:

- user_id
- timestamp
- document_id
- question
- response_status
- latency_ms

Cost drivers:

- Read requests
- Write requests
- Storage size

For the demo version, DynamoDB on-demand capacity is preferred because traffic is unpredictable.

---

### Amazon CloudWatch

CloudWatch will store logs and metrics.

Cost drivers:

- Log ingestion
- Log storage
- Custom metrics
- Alarms

For the demo version, logs should be kept minimal and retention should be configured to avoid unnecessary long-term storage cost.

---

### Amazon Bedrock

Amazon Bedrock will be treated as a future enhancement.

Cost drivers:

- Model invocations
- Input/output tokens
- Knowledge base usage
- Vector store usage

To avoid unexpected cost, Bedrock will not be added until the base AWS architecture is complete.

---

## Cost Optimization Decisions

- Use serverless services to avoid always-on compute.
- Keep S3 buckets private and apply lifecycle policies later.
- Use DynamoDB on-demand capacity for early unpredictable workloads.
- Set CloudWatch log retention instead of keeping logs forever.
- Avoid Bedrock until the core AWS services are tested.
- Monitor usage before increasing traffic.

---

## Billing Safety Plan

Before deploying to a real AWS account:

1. Create a billing alarm.
2. Use AWS Budgets.
3. Avoid public S3 access.
4. Deploy only the required services.
5. Delete unused resources after testing.
6. Avoid Bedrock until billing is understood.

---

## Summary

The project is designed to be low cost by using serverless AWS services and avoiding always-on infrastructure. The local MVP has no AWS cost, and the first AWS version will focus on S3, Lambda, API Gateway, DynamoDB, and CloudWatch before adding Amazon Bedrock.