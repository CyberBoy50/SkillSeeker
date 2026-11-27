---
name: container-image-basics
description: Scan a container image for known vulnerabilities and risky configuration before it reaches production.
domain: Cloud Security
level: intermediate
minutes: 60
frameworks:
  attack: [T1610]
  csf: [PR.PS-1]
tags: [containers, docker, images]
---
## Purpose

Scan a container image for known vulnerabilities and risky configuration before it reaches production.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Identify the base image, its tag, and whether the tag is pinned to a digest or a floating 'latest'.
2. Run a vulnerability scan on the image and record critical and high findings with their CVE IDs.
3. Check whether the image runs as root and whether a non-root user is defined.
4. Review the Dockerfile for secrets, copied credentials, or unnecessary packages and ports.
5. Check for a minimal base image and whether the image is signed or verified.
6. Produce a pass/fail verdict: block deployment on critical findings, or record accepted risks with an owner and expiry.

## Verification

The image scan report is attached, no critical finding is unacknowledged, and the container does not run as root.

## Common mistakes

Scanning only the final image and ignoring the base layer; accepting a critical CVE without an owner or date.

## Framework mapping

- MITRE ATT&CK: T1610
- NIST CSF 2.0: PR.PS-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
