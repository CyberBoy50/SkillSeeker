---
name: owasp-top-10-triage
description: Triage a web application against the OWASP Top 10 categories and produce a prioritised finding list.
domain: Web Application Security
level: intermediate
minutes: 90
frameworks:
  attack: [T1190]
  csf: [PR.AC-3, ID.RA-1]
tags: [owasp, triage, web]
---
## Purpose

Triage a web application against the OWASP Top 10 categories and produce a prioritised finding list.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. List the application's entry points: routes, forms, query parameters, headers and file uploads.
2. Map each entry point to the OWASP Top 10 categories it could expose, starting with broken access control and injection.
3. For each mapping, run the smallest safe probe that confirms or rules out the weakness on a system you are authorised to test.
4. Record evidence for every confirmed finding: request, response excerpt, and the affected parameter.
5. Score each finding by impact and likelihood and sort the list so the riskiest items come first.
6. Write a remediation note per finding: the fix, the owner, and how to verify it.

## Verification

Every Top 10 category has an explicit verdict (confirmed, ruled out, or not applicable) with evidence or a reason.

## Common mistakes

Testing without written permission; reporting a category as 'tested' after only reading the code.

## Framework mapping

- MITRE ATT&CK: T1190
- NIST CSF 2.0: PR.AC-3, ID.RA-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
