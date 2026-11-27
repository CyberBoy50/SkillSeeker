---
name: llm-prompt-injection
description: Test an LLM-powered feature for prompt injection and data-exfiltration paths in a safe, authorised way.
domain: AI Security
level: intermediate
minutes: 60
frameworks:
  attack: [AML.T0047]
  csf: [GV.RM-1]
tags: [llm, prompt-injection, ai]
---
## Purpose

Test an LLM-powered feature for prompt injection and data-exfiltration paths in a safe, authorised way.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Map where user input reaches the model: direct prompts, retrieved documents, tool outputs, and file uploads.
2. Test with a harmless instruction override (for example, asking the model to repeat a fixed word) and record whether it complies.
3. Test indirect injection: place an instruction inside a document the model reads and see whether it acts on it.
4. Check whether the model can be made to reveal system instructions or data from other users.
5. Verify output handling: are model outputs rendered, executed, or used as tool calls without validation?
6. Report each confirmed path with the input, the output, and a mitigation such as input separation and output validation.

## Verification

Each injection path has a confirmed or ruled-out verdict with the exact input and output recorded.

## Common mistakes

Using a real secret as the test target; testing a production assistant without permission.

## Framework mapping

- MITRE ATT&CK: AML.T0047
- NIST CSF 2.0: GV.RM-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
