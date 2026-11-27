---
name: xss-detection-basics
description: Detect reflected and stored cross-site scripting in user-controlled output and verify the fix.
domain: Web Application Security
level: beginner
minutes: 45
frameworks:
  attack: [T1059.007]
  csf: [PR.AC-3]
tags: [xss, javascript, input-validation]
---
## Purpose

Detect reflected and stored cross-site scripting in user-controlled output and verify the fix.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. List every place user input is reflected in a page: search results, error messages, profile fields, comments.
2. Submit a unique harmless marker string and confirm exactly where it appears in the response HTML.
3. Submit a benign probe that tests encoding, such as a marker wrapped in angle brackets, and observe whether it is escaped.
4. Check whether the probe executes in the browser context (stored XSS) or only in the immediate response (reflected XSS).
5. Record the input vector, the output location, and whether the application encodes output for its context.
6. Recommend context-aware output encoding plus a Content-Security-Policy, then re-test after the fix.

## Verification

The marker is always escaped or encoded in its output context and no probe executes; the re-test is recorded.

## Common mistakes

Using a real exploit payload in a shared environment; assuming input validation alone prevents XSS.

## Framework mapping

- MITRE ATT&CK: T1059.007
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
