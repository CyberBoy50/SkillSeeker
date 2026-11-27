---
name: threat-hunting-basics
description: Run a hypothesis-driven threat hunt from idea to finding using available logs.
domain: Threat Hunting
level: intermediate
minutes: 75
frameworks:
  attack: [TA0007]
  csf: [DE.AE-2]
tags: [threat-hunting, hunt]
---
## Purpose

Run a hypothesis-driven threat hunt from idea to finding using available logs.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Write a hypothesis: a specific adversary behaviour you expect to find, based on intelligence or a recent alert.
2. Define the data you need and confirm it exists and covers the time window before you start.
3. Query the data for the behaviour: rare processes, unusual logons, odd parent-child process pairs.
4. Investigate each hit: is it malicious, benign, or a detection gap in the existing rules?
5. If a hit is malicious, hand it to incident response with the evidence; if benign, record why.
6. Close the hunt with a short report: the hypothesis, the queries, the hits, and any new detection rule proposed.

## Verification

The hypothesis, the queries, and the outcome of every hit are recorded; at least one detection improvement comes out of the hunt.

## Common mistakes

Hunting without a hypothesis; running queries on data that does not cover the window.

## Framework mapping

- MITRE ATT&CK: TA0007
- NIST CSF 2.0: DE.AE-2

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
