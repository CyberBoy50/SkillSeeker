---
name: aws-iam-review
description: Review AWS IAM for over-privileged identities, unused access, and missing MFA using the console or CLI.
domain: Cloud Security
level: intermediate
minutes: 75
frameworks:
  attack: [T1078.004]
  csf: [PR.AC-1, PR.AC-6]
tags: [aws, iam, cloud]
---
## Purpose

Review AWS IAM for over-privileged identities, unused access, and missing MFA using the console or CLI.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. List all IAM users, roles and groups, and note which have administrative or wildcard (*) permissions.
2. Check the credential report for access keys older than 90 days and passwords that have never been used.
3. Verify MFA is enabled for console users, especially the root user and administrators.
4. Review trust policies on roles to confirm only the intended principals can assume them.
5. Flag any policy that grants iam:* or * on * and propose a least-privilege replacement.
6. Record findings with the principal name, the permission, and the suggested scoped policy.

## Verification

No human identity holds standing admin rights without MFA; unused keys are listed for removal; every wildcard grant has a justification or a fix.

## Common mistakes

Editing policies in production without a change window; treating the root user like an ordinary account.

## Framework mapping

- MITRE ATT&CK: T1078.004
- NIST CSF 2.0: PR.AC-1, PR.AC-6

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
