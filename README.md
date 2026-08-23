\# Smart Document Processing Pipeline



An event-driven serverless document processing pipeline built on AWS.



When a text document is uploaded to Amazon S3, an S3 ObjectCreated event automatically triggers AWS Lambda. The Lambda processes the document, generates metadata, and stores the results in a separate output bucket.



The project also includes error handling, failure tracking, CloudWatch monitoring, and SNS email alerts.



\## Architecture



User

&#x20; ↓

Amazon S3 Input Bucket

&#x20; ↓

AWS Lambda

&#x20; ↓

┌───────────────────────┐

│                       │

Success               Failure

│                       │

↓                       ↓

Processed S3           Failed S3

│                       │

↓                       ↓

Metadata JSON          Error Metadata

&#x20;                       │

&#x20;                       ↓

&#x20;                  CloudWatch

&#x20;                       │

&#x20;                       ↓

&#x20;                 CloudWatch Alarm

&#x20;                       │

&#x20;                       ↓

&#x20;                      SNS

&#x20;                       │

&#x20;                       ↓

&#x20;                     Email



\## AWS Services Used



\- Amazon S3

\- AWS Lambda

\- Amazon CloudWatch

\- Amazon SNS

\- AWS IAM



\## Features



\- Event-driven document processing

\- S3 ObjectCreated triggers

\- Automatic text processing

\- Document metadata generation

\- Success and failure workflows

\- Exception handling

\- CloudWatch logging

\- CloudWatch error monitoring

\- SNS email notifications



\## S3 Structure



\### Input Bucket



incoming/



\### Output Bucket



processed/

failed/



\## Document Metadata



Successful processing generates JSON metadata containing:



\- File name

\- File size

\- Content type

\- Processing status



Failed processing generates JSON metadata containing:



\- File name

\- Processing status

\- Error type

\- Error message



\## Current Architecture



The application currently processes UTF-8 text files uploaded to the `incoming/` prefix in Amazon S3.



Future improvements include CI/CD deployment using AWS CodePipeline.

