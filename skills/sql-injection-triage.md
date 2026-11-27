---
name: sql-injection-triage
description: Confirm or rule out SQL injection in a parameter using safe, non-destructive probes and error analysis.
domain: Web Application Security
level: intermediate
minutes: 60
frameworks:
  attack: [T1190]
  csf: [PR.AC-3]
tags: [sql, injection, database]
---
## Purpose

Confirm or rule out SQL injection in a parameter using safe, non-destructive probes and error analysis.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Identify parameters that reach a database query: search boxes, IDs in URLs, login fields, sort and filter values.
2. Send a single quote and a harmless boolean probe (for example 1 AND 1=1 vs 1 AND 1=2) and compare the responses.
3. Look for database error text, timing changes, or content differences between the true and false probes.
4. If a difference appears, repeat the probe with a different value to confirm it is repeatable and not noise.
5. Classify the finding (error-based, boolean-based, or time-based) and note the affected parameter and query context.
6. Recommend parameterised queries as the fix and a regression test that repeats the probe after the patch.

## Verification

The true/false probes produce clearly different, repeatable results, or the parameter is documented as not injectable with evidence.

## Common mistakes

Running destructive payloads such as DROP or DELETE; treating one error message as proof without a repeat probe.

## Framework mapping

- MITRE ATT&CK: T1190
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
