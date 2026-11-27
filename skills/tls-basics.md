---
name: tls-basics
description: Check a service's TLS configuration: certificate validity, protocol version, and common misconfigurations.
domain: Network Security
level: beginner
minutes: 30
frameworks:
  attack: [T1557]
  csf: [PR.AC-3]
tags: [tls, ssl, certificate]
---
## Purpose

Check a service's TLS configuration: certificate validity, protocol version, and common misconfigurations.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Connect to the service and record the certificate's subject, issuer, and expiry date.
2. Check the negotiated protocol version and confirm TLS 1.2 or higher is used.
3. Verify the certificate chain validates and the hostname matches the certificate.
4. Note the certificate's remaining lifetime and whether renewal is automated.
5. Check for a redirect from HTTP to HTTPS and for HSTS on the HTTPS response.
6. Report the findings and set a reminder before the certificate expires.

## Verification

The certificate is valid, unexpired, and hostname-matched, TLS 1.2+ is negotiated, and HTTP redirects to HTTPS.

## Common mistakes

Ignoring an expiry warning; trusting a self-signed certificate in production.

## Framework mapping

- MITRE ATT&CK: T1557
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
