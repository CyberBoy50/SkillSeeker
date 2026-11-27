---
name: web-security-headers
description: Check a web application's HTTP security headers and fix the gaps that expose it to clickjacking, MIME sniffing and downgrade attacks.
domain: Web Application Security
level: beginner
minutes: 30
frameworks:
  attack: [T1204]
  csf: [PR.AC-3]
tags: [headers, http, hardening]
---
## Purpose

Check a web application's HTTP security headers and fix the gaps that expose it to clickjacking, MIME sniffing and downgrade attacks.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Fetch the target's response headers with curl -I or a browser's developer tools and record every security header present.
2. Check for Strict-Transport-Security with a max-age of at least 31536000 and includeSubDomains.
3. Check for Content-Security-Policy; note whether it is missing, report-only, or allows unsafe-inline.
4. Check X-Frame-Options (DENY or SAMEORIGIN) or a frame-ancestors CSP directive.
5. Check X-Content-Type-Options: nosniff, Referrer-Policy, and Permissions-Policy.
6. Compare the result against the application's risk profile and list each missing or weak header as a finding with severity.
7. Apply the fix in the web server or application config, redeploy, and re-fetch the headers to confirm the change.

## Verification

Re-fetching the headers shows every required header present with the intended values; no header is report-only in production.

## Common mistakes

Treating a report-only CSP as protection; forgetting HSTS on subdomains; copying a CSP from another site without testing it.

## Framework mapping

- MITRE ATT&CK: T1204
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
