---
name: graphql-security-basics
description: Review a GraphQL endpoint for introspection exposure, query depth abuse, and broken authorisation.
domain: API Security
level: intermediate
minutes: 60
frameworks:
  attack: [T1190]
  csf: [PR.AC-3]
tags: [graphql, api]
---
## Purpose

Review a GraphQL endpoint for introspection exposure, query depth abuse, and broken authorisation.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Confirm the endpoint exists and whether introspection is enabled in non-production versus production.
2. Send a deeply nested query and a very large query and record whether depth or complexity limits reject them.
3. Request a field or object that belongs to another user and check whether authorisation is enforced per field.
4. Look for batching abuse: many operations in one request and whether any limit applies.
5. Note whether errors leak schema details, stack traces, or internal paths.
6. Recommend disabling introspection in production, adding depth/complexity limits, and field-level authorisation checks.

## Verification

Introspection is off in production, deep and oversized queries are rejected, and cross-user field access fails.

## Common mistakes

Running introspection dumps against a production API you do not own; assuming the gateway enforces authorisation.

## Framework mapping

- MITRE ATT&CK: T1190
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
