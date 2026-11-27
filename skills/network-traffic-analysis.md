---
name: network-traffic-analysis
description: Analyse captured network traffic to identify suspicious flows, protocols, and data movement.
domain: Network Security
level: intermediate
minutes: 75
frameworks:
  attack: [T1071]
  csf: [DE.CM-1]
tags: [network, pcap, traffic]
---
## Purpose

Analyse captured network traffic to identify suspicious flows, protocols, and data movement.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Confirm the capture scope: interface, time window, and whether it is full packets or metadata only.
2. Summarise conversations by host pair and protocol, and rank them by volume.
3. Flag traffic to rare or newly seen external destinations, non-standard ports, and cleartext credentials.
4. Follow the largest and strangest flows and note what was transferred and in which direction.
5. Check DNS queries for long, encoded, or high-entropy names that suggest tunnelling.
6. Write the findings with flow summaries, the suspicious indicators, and what to investigate next.

## Verification

Conversations are ranked, anomalies are listed with evidence, and DNS is checked for tunnelling signs.

## Common mistakes

Treating encrypted traffic as automatically safe; analysing a capture without knowing its scope.

## Framework mapping

- MITRE ATT&CK: T1071
- NIST CSF 2.0: DE.CM-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
