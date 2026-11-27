---
name: cloud-storage-misconfig
description: Find publicly exposed cloud storage buckets and objects and close the exposure safely.
domain: Cloud Security
level: beginner
minutes: 45
frameworks:
  attack: [T1530]
  csf: [PR.AC-3]
tags: [cloud, storage, s3]
---
## Purpose

Find publicly exposed cloud storage buckets and objects and close the exposure safely.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Inventory storage buckets in the account and record each bucket's public-access setting.
2. Check bucket policies and ACLs for grants to AllUsers or AuthenticatedUsers.
3. List objects in any bucket flagged public and note whether any contain sensitive data.
4. Verify whether versioning, encryption at rest, and access logging are enabled.
5. Remediate by removing the public grant or applying block-public-access, then re-check the bucket.
6. Document the bucket, the exposure, and the fix, and add a recurring check to the team's routine.

## Verification

No bucket grants public read; block-public-access is on where appropriate; encryption and logging are confirmed.

## Common mistakes

Making a bucket private without checking which application reads from it; assuming the console default is safe.

## Framework mapping

- MITRE ATT&CK: T1530
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
