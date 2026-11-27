---
name: incident-response-first-hour
description: Run the first hour of an incident response: confirm, contain, communicate, and preserve evidence.
domain: Incident Response
level: intermediate
minutes: 60
frameworks:
  attack: [TA0040]
  csf: [RS.AN-1, RS.CO-1]
tags: [incident-response, ir]
---
## Purpose

Run the first hour of an incident response: confirm, contain, communicate, and preserve evidence.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Confirm the incident: validate the alert with at least two independent pieces of evidence.
2. Declare the incident, name an incident lead, and open a single coordination channel.
3. Contain first: isolate affected hosts or revoke compromised credentials before deeper analysis.
4. Preserve evidence: capture memory and disk images and export relevant logs before they rotate.
5. Notify stakeholders with a short factual update: what is known, what is unknown, and what is being done.
6. Start the timeline and log every action with a timestamp and the person who took it.

## Verification

The incident is declared with a lead, containment is done, evidence is preserved, and the timeline is started.

## Common mistakes

Investigating for hours before containing; notifying stakeholders with guesses instead of facts.

## Framework mapping

- MITRE ATT&CK: TA0040
- NIST CSF 2.0: RS.AN-1, RS.CO-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
