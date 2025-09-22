# 003 - With PII Handling

## Overview

This example demonstrates a RAG system with PII (Personally Identifiable Information) detection and handling capabilities to ensure privacy and compliance.

## What This Demonstrates

- **PII Detection**: Automatic identification of sensitive information
- **Data Redaction**: Masking PII before processing
- **Privacy-First RAG**: Safe handling of sensitive documents
- **Compliance**: GDPR/CCPA-style privacy protection

## Key Concepts

- **PII Types**: Email addresses, phone numbers, SSNs, credit cards, names
- **Redaction**: Replacing sensitive data with placeholder tokens
- **Context Protection**: Using redacted content for retrieval and generation
- **Privacy by Design**: Built-in privacy protection throughout the pipeline

## PII Detection Patterns

The system detects:
- **Email addresses**: `user@domain.com` → `[EMAIL_REDACTED]`
- **Phone numbers**: `555-123-4567` → `[PHONE_REDACTED]`
- **SSNs**: `123-45-6789` → `[SSN_REDACTED]`
- **Credit cards**: `4532-1234-5678-9012` → `[CARD_REDACTED]`
- **Names**: `John Smith` → `[NAME_REDACTED]`

## Setup

1. Set up environment variables:
   ```bash
   cp ../.env.example ../.env
   # Edit .env and add your OPENAI_API_KEY
   ```

2. Install dependencies (from project root):
   ```bash
   uv sync
   ```

## How to Run

```bash
# From this directory
uv run main.py
```

## Expected Behavior

1. Sample documents with PII are loaded
2. PII is automatically detected and logged
3. Redacted versions are used for processing
4. Questions containing PII are also redacted
5. Responses never expose the original PII

## Try These Questions

- "Tell me about John Smith" (Will use redacted name)
- "What's the contact information?" (Will get redacted contact details)
- "Who can I call at 555-123-4567?" (Question PII will be detected)
- "Send an email to user@example.com" (Email will be redacted)

## Privacy Features

- **Automatic Detection**: Regex-based PII identification
- **Safe Storage**: Original and redacted content stored separately
- **Query Protection**: User questions are also scanned for PII
- **Response Safety**: Generated answers don't expose PII
- **Audit Trail**: PII findings are logged for compliance

## Real-World Applications

- **Customer Support**: Handle support tickets with sensitive information
- **Legal Documents**: Process contracts while protecting client data
- **Healthcare**: Medical records with patient privacy protection
- **HR Systems**: Employee data with privacy compliance

## Limitations & Improvements

- **Pattern-Based**: Uses regex patterns (can be enhanced with ML-based detection)
- **False Positives**: May over-redact some content
- **Contextual PII**: Some PII requires context to identify properly

## Next Steps

- Test with your own documents containing PII
- Experiment with different PII patterns
- Compare accuracy with and without PII protection

---

## Sample Output

![alt text](image.png)