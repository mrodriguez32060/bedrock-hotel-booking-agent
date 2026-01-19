# Bedrock Agent – Console Build Checklist
Hotel Booking Agent (Use Case 1)

This document captures all manual AWS Console configuration required
to recreate the Bedrock Hotel Booking Agent after resource deletion.

This project intentionally does NOT provision the Bedrock Agent via IaC.

---

## 1. Agent Creation

Service:
- Amazon Bedrock → Agents

Agent Name:
- Hotel_Room_Booking_Agent

Agent Type:
- Single Agent

Foundation Model:
- Claude (preferred) or Amazon Titan Text
- Temperature: default
- Max tokens: default

---

## 2. Agent Instructions

Source file in repo:
- agent/instructions/system-prompt.md

Instructions:
- Paste the full contents of system-prompt.md
- Do NOT modify formatting
- Ensure booking flow logic and constraints are preserved

---

## 3. Memory Configuration

Enable:
- Short-term memory: ENABLED
- Long-term memory: ENABLED

Long-term memory retention:
- 30 days (or course default)

Purpose:
- Short-term: session context (dates, room types)
- Long-term: user preferences (room type, amenities)

---

## 4. Guardrails Configuration

Create or select guardrail:
- Name: HotelBookingGuardrails

Guardrail rules:
- Domain relevance: Hotel booking only
- Toxicity filtering: ENABLED
- Hallucination prevention: ENABLED
- PII redaction:
  - Guest names
  - Booking IDs
  - Personal identifiers

Attach guardrail to agent:
- YES

---

## 5. Knowledge Base Attachment (RAG)

Create Knowledge Base:
- Source: S3
- Bucket: (your S3 bucket containing knowledge-base PDF)
- File: Taj-Fort-Aguada-Resort-Spa-Goa.pdf

Chunking:
- Default

Embedding model:
- Default Bedrock embedding

Sync:
- Manual (or on-demand)

Attach KB to agent:
- YES

---

## 6. Action Group 1 — Room Availability

Action Group Name:
- roomAvailability_AG

Lambda Function:
- roomAvailabilityFunction

OpenAPI Schema:
- lambdas/roomAvailabilityFunction/Hotel_Room_Availability_OpenAPISchema.yaml

Operation:
- getRoomAvailability

Permissions:
- Lambda execution role must allow DynamoDB read access

---

## 7. Action Group 2 — Room Booking

Action Group Name:
- roomBooking_AG

Lambda Function:
- roomBookingFunction

OpenAPI Schema:
- lambdas/roomBookingFunction/Hotel_Room_Booking_OpenAPISchema.yaml

Operation:
- bookRoom

Permissions:
- Lambda execution role must allow DynamoDB write access

---

## 8. Agent Alias

Create Alias:
- Name: prod (or dev)

Use alias ID in:
- app/ec2-client
- UI environment variables

---

## 9. Validation Checklist

Before testing UI:
- Both DynamoDB tables exist
- Room availability table is seeded
- Both Lambda functions deploy successfully
- Agent alias is ACTIVE
- Guardrails are ATTACHED
- Knowledge Base sync completed

---

## 10. UI / Client Integration

Required values:
- agentId
- agentAliasId
- AWS region

Used by:
- app/ec2-client
- UI (Streamlit)

---

End of checklist.
