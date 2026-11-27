---
name: ios-app-basics
description: Perform a baseline security review of an iOS app: entitlements, storage, and transport security.
domain: Mobile Security
level: beginner
minutes: 60
frameworks:
  attack: [T1417]
  csf: [PR.AC-3]
tags: [ios, mobile]
---
## Purpose

Perform a baseline security review of an iOS app: entitlements, storage, and transport security.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Identify the app's entitlements and bundle configuration from the authorised IPA or device build.
2. Check App Transport Security settings and whether any domain is exempted from HTTPS.
3. Look for sensitive data in the keychain, user defaults, and cached files.
4. Verify the app does not log sensitive values and that pasteboard use is limited.
5. Check for jailbreak detection and code-injection protections appropriate to the app's risk.
6. Report findings with the setting or file involved and the recommended fix.

## Verification

ATS is enforced without unjustified exemptions, sensitive data is in the keychain, and logs are clean.

## Common mistakes

Testing an app you do not own; assuming the App Store review guarantees security.

## Framework mapping

- MITRE ATT&CK: T1417
- NIST CSF 2.0: PR.AC-3

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
