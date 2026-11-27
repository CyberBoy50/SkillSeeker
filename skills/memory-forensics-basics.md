---
name: memory-forensics-basics
description: Perform a first-pass memory forensic triage on a captured image: processes, network, and injected code.
domain: Digital Forensics
level: intermediate
minutes: 90
frameworks:
  attack: [T1055]
  csf: [DE.CM-1, RS.AN-1]
tags: [forensics, memory, dfir]
---
## Purpose

Perform a first-pass memory forensic triage on a captured image: processes, network, and injected code.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Verify the image hash and record the acquisition details: host, time, tool, and operator.
2. List processes and note any with no parent, an unusual path, or a mismatched name.
3. Check network connections and map each one to its owning process.
4. Look for injected code, hollowed processes, and unsigned modules loaded in trusted processes.
5. Extract command-line history and recently used artefacts for the suspicious processes.
6. Summarise the findings with process IDs and evidence, and preserve the image and your notes.

## Verification

The process list, network map, and injection check are all recorded with the image hash; nothing was run on the live host.

## Common mistakes

Analysing the live machine instead of an image; skipping the hash check.

## Framework mapping

- MITRE ATT&CK: T1055
- NIST CSF 2.0: DE.CM-1, RS.AN-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
