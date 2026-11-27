---
name: ai-model-risk-basics
description: Run a baseline risk review of an AI feature: data, model behaviour, and failure modes.
domain: AI Security
level: beginner
minutes: 45
frameworks:
  attack: [AML.T0000]
  csf: [GV.RM-1, MAP-1]
tags: [ai, risk, governance]
---
## Purpose

Run a baseline risk review of an AI feature: data, model behaviour, and failure modes.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Describe the feature: what the model does, who uses it, and what data it sees.
2. List the data sources and check for personal or sensitive data in training or retrieval data.
3. Identify failure modes: hallucinations, biased outputs, and unsafe actions taken on model output.
4. Check logging and monitoring: are prompts, outputs, and errors recorded, and who can read them?
5. Review the human-in-the-loop: who approves consequential actions, and what happens when the model is wrong?
6. Write the risk summary with the top three risks, their owners, and the controls in place or missing.

## Verification

The feature, its data, its failure modes, and its human oversight are all documented with named owners.

## Common mistakes

Reviewing the model without reviewing the data it sees; assuming a guardrail removes the risk.

## Framework mapping

- MITRE ATT&CK: AML.T0000
- NIST CSF 2.0: GV.RM-1, MAP-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
