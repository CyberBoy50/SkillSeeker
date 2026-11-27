# SkillSeeker

A standalone cybersecurity skill-library runner — a CLI that works **without any coding agent**.

## What it is

SkillSeeker bundles an original starter library of **24 skills** (agentskills.io style: YAML frontmatter + step-by-step Markdown) across 12 domains — web app security, API security, cloud, SOC/triage, forensics, mobile, network, AI security, IAM, incident response, threat hunting and vulnerability management — and adds a real runner on top:

- `list` — list skills, filter by domain
- `search` — search by keyword, domain, or framework ID (e.g. `T1190`, `PR.AC-3`)
- `show` — print a skill's full steps
- `run` — run **deterministic live checks** behind the web/API skill family against a target URL: security headers, cookie flags, robots.txt, redirect chain, TLS basics
- `learn` — a guided **CEH learning path** that orders all 24 skills into 6 phases and tracks progress
- `stats` / `validate` — library statistics and frontmatter validation
- JSON output (`--format json`) on every command; fully offline except the optional live URL checks

## Upgrade over the original

SkillSeeker is an upgrade of the **Anthropic-Cybersecurity-Skills** library by mukul975 — https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0, 36,140 stars, 818 skills across 34 domains, mapped to MITRE ATT&CK, NIST CSF 2.0, MITRE ATLAS, D3FEND, NIST AI RMF and MITRE F3, agentskills.io standard). That library is guidance only: it has **no standalone runner, no scanner, and no tests of its own** — it only works inside a coding agent (Claude Code, Copilot, Cursor, etc.).

SkillSeeker adds what it lacks:

| | Original library | SkillSeeker |
|---|---|---|
| Skills | 818 files (guidance only) | 24 original starter skills, written for this project |
| Runner | None — needs an AI coding agent | Standalone Python CLI, stdlib only, no agent needed |
| Live checks | None | Real header/TLS/robots/redirect/cookie checks on a target |
| Learning path | None | Ordered CEH path with progress tracking |
| Tests | None of its own | 46-test unittest suite, all passing |
| Offline | Needs an agent + model | Fully offline except optional live URL checks |

The 24 bundled skills are **original content written for SkillSeeker** — the original's 818 skill files were not copied. Framework mappings in the frontmatter (ATT&CK technique IDs, NIST CSF subcategories) follow the same agentskills.io convention as the original.

## Install

Python 3.8+ required. No dependencies — standard library only.

```bash
git clone https://github.com/CyberBoy50/SkillSeeker.git
cd SkillSeeker
python3 skillseeker.py list
```

## Usage

```bash
# List all skills / filter by domain
python3 skillseeker.py list
python3 skillseeker.py list --domain "AI Security"

# Search by keyword, domain, or framework ID
python3 skillseeker.py search injection
python3 skillseeker.py search injection --framework T1190
python3 skillseeker.py search headers --format json

# Show a skill's full steps
python3 skillseeker.py show tls-basics
python3 skillseeker.py show web-security-headers --format json

# Run live checks on a target you own / are authorised to test
python3 skillseeker.py run http://127.0.0.1:8000/
python3 skillseeker.py run https://example.com/ --allow example.com --format json

# CEH learning path
python3 skillseeker.py learn
python3 skillseeker.py learn --next
python3 skillseeker.py learn --done tls-basics
python3 skillseeker.py learn --reset

# Library stats and validation
python3 skillseeker.py stats
python3 skillseeker.py validate
```

### Scope safety on `run`

- `localhost` / `127.0.0.1` targets are allowed by default.
- Any other host is **denied** unless you pass `--allow <host>`, which is your confirmation that you are authorised to test it. Exit code 2 on scope denial, and nothing is probed.

## Example output

```
$ python3 skillseeker.py run http://127.0.0.1:8000/
SkillSeeker run — http://127.0.0.1:8000/
Findings: 9 High: 2, Info: 3, Low: 3, Medium: 1
  [High  ] Missing Strict-Transport-Security (HSTS) — strict-transport-security not present in response headers
  [High  ] Missing Content-Security-Policy — content-security-policy not present in response headers
  [Medium] Plain HTTP (no TLS) — Target uses http:// — traffic is unencrypted; use https:// in production
  ...
```

## Tests

```bash
python3 -m unittest test_skillseeker
# Ran 46 tests — OK (46 passed, 0 failed)
```

## Skill format

Every skill in `skills/` is a Markdown file with YAML frontmatter:

```yaml
---
name: tls-basics
description: Check a service's TLS configuration...
domain: Network Security
level: beginner
minutes: 30
frameworks:
  attack: [T1557]
  csf: [PR.AC-3]
tags: [tls, ssl, certificate]
---
```

Followed by Purpose, When to use, Prerequisites, numbered Steps, Verification, Common mistakes, and Framework mapping sections. Add your own skills by dropping a file in `skills/` — `validate` checks the format.

## Disclaimer

AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.

## License

Apache License 2.0 — see `LICENSE`. The original Anthropic-Cybersecurity-Skills library is also Apache-2.0; this project keeps that license.
