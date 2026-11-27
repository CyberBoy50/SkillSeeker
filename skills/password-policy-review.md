---
name: password-policy-review
description: Review a password and authentication policy against current best practice and measure its gaps.
domain: Identity & Access Management
level: beginner
minutes: 30
frameworks:
  attack: [T1110]
  csf: [PR.AC-1]
tags: [passwords, iam, auth]
---
## Purpose

Review a password and authentication policy against current best practice and measure its gaps.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Read the current policy: length, complexity, rotation, lockout, and MFA requirements.
2. Compare length rules against modern guidance: long passphrases beat forced complexity and frequent rotation.
3. Check whether breached-password screening is in place for new and changed passwords.
4. Verify MFA is required for privileged accounts and available for all users.
5. Check lockout and throttling behaviour so credential stuffing is slowed without locking out real users.
6. Report the gaps with the policy clause, the risk, and the recommended change.

## Verification

The policy is documented clause by clause with a verdict per clause and a prioritised fix list.

## Common mistakes

Recommending forced 30-day rotation; treating a written policy as proof it is enforced.

## Framework mapping

- MITRE ATT&CK: T1110
- NIST CSF 2.0: PR.AC-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
