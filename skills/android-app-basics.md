---
name: android-app-basics
description: Perform a baseline security review of an Android app: manifest, storage, and network behaviour.
domain: Mobile Security
level: beginner
minutes: 60
frameworks:
  attack: [T1417]
  csf: [PR.AC-3]
tags: [android, mobile]
---
## Purpose

Perform a baseline security review of an Android app: manifest, storage, and network behaviour.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Decompile or inspect the APK you are authorised to review and read the manifest for permissions and exported components.
2. List requested permissions and flag dangerous ones the app does not need for its stated purpose.
3. Check exported activities, services, and receivers for missing permission protection.
4. Look for sensitive data in shared preferences, databases, and logs, and whether backups are allowed.
5. Check network traffic for cleartext HTTP and certificate validation behaviour.
6. Report each issue with the component, the risk, and the recommended fix.

## Verification

Permissions are justified, no component is needlessly exported, and no sensitive data is stored in cleartext.

## Common mistakes

Testing an app you do not own; trusting the store description instead of the manifest.

## Framework mapping

- MITRE ATT&CK: T1417
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
