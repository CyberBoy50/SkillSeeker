---
name: api-auth-review
description: Review an API's authentication and authorisation: tokens, object-level access, and rate limiting.
domain: API Security
level: intermediate
minutes: 60
frameworks:
  attack: [T1078]
  csf: [PR.AC-1, PR.AC-3]
tags: [api, auth, tokens]
---
## Purpose

Review an API's authentication and authorisation: tokens, object-level access, and rate limiting.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Inventory the API endpoints and note which require authentication and which are public by design.
2. Test an endpoint with no token, an expired token, and a token belonging to a different user.
3. Try accessing another user's object by changing an ID in the path or body (object-level authorisation test).
4. Check token handling: expiry, rotation, storage, and whether tokens leak in URLs or logs.
5. Send a burst of requests and record whether rate limiting or lockout engages.
6. Report each gap with the endpoint, the test performed, and the expected versus actual result.

## Verification

Unauthenticated and cross-user requests are rejected with 401/403; rate limiting engages under burst traffic.

## Common mistakes

Testing with a real user's token without their consent; assuming a 200 response means the request was authorised.

## Framework mapping

- MITRE ATT&CK: T1078
- NIST CSF 2.0: PR.AC-1, PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
