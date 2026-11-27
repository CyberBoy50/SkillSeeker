#!/usr/bin/env python3
"""SkillSeeker — a standalone skill-library runner.

An upgrade of the Anthropic-Cybersecurity-Skills library
(https://github.com/mukul975/Anthropic-Cybersecurity-Skills, Apache-2.0,
36,140 stars, 818 skills across 34 domains, agentskills.io standard).
The original is guidance only: no runner, no scanner, no tests of its own.
SkillSeeker bundles an original starter library and adds a real CLI:
list/search/show, deterministic live checks behind the web/API skill
family, and a guided CEH learning path. Works fully offline except the
optional live URL checks. Stdlib only.

AUTHORIZED USE ONLY — only test systems you own or have written
permission to test. The operator alone is responsible.
"""
import argparse
import json
import os
import re
import socket
import ssl
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1.0.0"
DISCLAIMER = ("AUTHORIZED USE ONLY — only test systems you own or have "
              "written permission to test. The operator alone is responsible.")
SKILLS_DIR = Path(__file__).resolve().parent / "skills"
REQUIRED_FIELDS = ["name", "description", "domain", "level"]

# CEH learning path: ordered phases of skill names from the bundled library.
LEARNING_PATH = [
    ("Phase 1 — Foundations", ["password-policy-review", "tls-basics", "log-triage-basics"]),
    ("Phase 2 — Recon & Network", ["network-traffic-analysis", "threat-hunting-basics"]),
    ("Phase 3 — Web & API", ["web-security-headers", "xss-detection-basics",
                             "owasp-top-10-triage", "sql-injection-triage",
                             "api-auth-review", "graphql-security-basics"]),
    ("Phase 4 — Cloud & Mobile", ["cloud-storage-misconfig", "aws-iam-review",
                                  "container-image-basics", "android-app-basics",
                                  "ios-app-basics"]),
    ("Phase 5 — Defence & Response", ["soc-alert-triage", "phishing-email-analysis",
                                      "vulnerability-prioritization",
                                      "incident-response-first-hour"]),
    ("Phase 6 — Forensics & AI", ["memory-forensics-basics", "disk-timeline-basics",
                                  "llm-prompt-injection", "ai-model-risk-basics"]),
]
PATH_ORDER = [name for _phase, names in LEARNING_PATH for name in names]


def progress_file():
    env = os.environ.get("SKILLSEEKER_PROGRESS_FILE")
    if env:
        return Path(env)
    return Path.home() / ".skillseeker-progress.json"


def load_progress():
    try:
        data = json.loads(progress_file().read_text())
        if isinstance(data, dict):
            return set(data.get("done", []))
    except (OSError, ValueError):
        pass
    return set()


def save_progress(done):
    try:
        progress_file().write_text(json.dumps({"done": sorted(done)}, indent=2))
    except OSError as exc:
        print(f"warning: could not save progress: {exc}", file=sys.stderr)


# ---------------------------------------------------------------- frontmatter
def parse_frontmatter(text):
    """Parse the YAML frontmatter of a skill file (small subset, no deps).

    Supports `key: value`, inline lists `[a, b]`, block lists (`- item`),
    and one level of nesting under `frameworks:`.
    """
    if not text.startswith("---"):
        raise ValueError("missing frontmatter delimiter")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("unterminated frontmatter")
    raw = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    fm, current, parent = {}, None, None
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith("  ") or line.startswith("\t"):
            stripped = line.strip()
            if stripped.startswith("- "):
                val = stripped[2:].strip()
                if parent is not None and current is not None:
                    fm[parent][current].append(val)
                elif current is not None:
                    fm.setdefault(current, []).append(val)
            elif ":" in stripped:
                key, _, val = stripped.partition(":")
                if parent is not None:
                    fm[parent][key.strip()] = _scalar(val.strip())
                    current = key.strip()
            continue
        if line.startswith("- "):
            if current is not None:
                fm.setdefault(current, []).append(line[2:].strip())
            continue
        key, _, val = line.partition(":")
        key, val = key.strip(), val.strip()
        if val == "":
            # Could be a block list or a nested mapping (frameworks:).
            fm[key] = {} if key == "frameworks" else []
            parent = key if key == "frameworks" else None
            current = key
        else:
            fm[key] = _scalar(val)
            parent, current = None, key
    return fm, body


def _scalar(val):
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        return [v.strip().strip("'\"") for v in inner.split(",")] if inner else []
    return val.strip("'\"")


def load_library(skills_dir=SKILLS_DIR):
    """Load every skill file; returns (skills_by_name, errors)."""
    skills, errors = {}, []
    if not Path(skills_dir).is_dir():
        return skills, [f"skills directory not found: {skills_dir}"]
    for path in sorted(Path(skills_dir).glob("*.md")):
        try:
            fm, body = parse_frontmatter(path.read_text())
        except (OSError, ValueError) as exc:
            errors.append(f"{path.name}: {exc}")
            continue
        missing = [f for f in REQUIRED_FIELDS if not fm.get(f)]
        if missing:
            errors.append(f"{path.name}: missing fields {missing}")
            continue
        if fm["name"] != path.stem:
            errors.append(f"{path.name}: name '{fm['name']}' does not match filename")
            continue
        if fm["name"] in skills:
            errors.append(f"{path.name}: duplicate skill name '{fm['name']}'")
            continue
        skills[fm["name"]] = {"file": path.name, "body": body, **fm}
    return skills, errors


# ------------------------------------------------------------------- output
def emit(data, fmt, text_fn):
    if fmt == "json":
        print(json.dumps(data, indent=2))
    else:
        print(text_fn(data))


def banner():
    print(f"SkillSeeker v{VERSION} — {DISCLAIMER}", file=sys.stderr)


# -------------------------------------------------------------- live checks
def _resolve_host(host):
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        return None


def check_scope(url, allow):
    """Scope gate: localhost by default; anything else needs --allow <host>."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return False, f"unsupported scheme '{parsed.scheme}' (http/https only)"
    host = parsed.hostname
    if not host:
        return False, "no host in URL"
    if host in ("localhost", "127.0.0.1", "::1"):
        return True, ""
    if allow and (host == allow or host.endswith("." + allow)):
        return True, ""
    return False, (f"target '{host}' is outside the default scope (localhost only). "
                   f"Only test systems you own or have written permission to test; "
                   f"pass --allow {host} to confirm you are authorised.")


def _fetch(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": "SkillSeeker/1.0"})
    opener = urllib.request.build_opener(NoRedirectHandler())
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read(4096), None
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(4096), None
    except Exception as exc:  # timeout, DNS, refused, TLS errors
        return None, {}, b"", str(exc)


class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def run_checks(url, timeout=10):
    """Deterministic checks behind the web/API skill family."""
    findings = []

    def add(check, severity, title, detail):
        findings.append({"check": check, "severity": severity,
                         "title": title, "detail": detail})

    # 1. Fetch with redirect chain recorded manually.
    chain, current = [], url
    status, headers, _body, err = None, {}, b"", None
    for _ in range(5):
        status, headers, _body, err = _fetch(current, timeout)
        chain.append({"url": current, "status": status})
        if err is not None or status is None:
            break
        loc = headers.get("Location")
        if status in (301, 302, 303, 307, 308) and loc:
            current = urllib.parse.urljoin(current, loc)
            continue
        break
    if err is not None or status is None:
        add("reachability", "Info", "Target unreachable",
            f"Could not fetch {url}: {err}")
        return {"target": url, "redirect_chain": chain, "findings": findings}
    if len(chain) > 1:
        add("redirects", "Info", f"Redirect chain of {len(chain)} hops",
            " -> ".join(f"{c['status'] or '?'} {c['url']}" for c in chain))
    if status and status >= 400:
        add("reachability", "Medium", f"HTTP {status} on target",
            f"{url} returned HTTP {status}")

    # 2. Security headers.
    expected = {
        "strict-transport-security": ("High", "Missing Strict-Transport-Security (HSTS)"),
        "content-security-policy": ("High", "Missing Content-Security-Policy"),
        "x-frame-options": ("Medium", "Missing X-Frame-Options"),
        "x-content-type-options": ("Low", "Missing X-Content-Type-Options: nosniff"),
        "referrer-policy": ("Low", "Missing Referrer-Policy"),
        "permissions-policy": ("Low", "Missing Permissions-Policy"),
    }
    lowered = {k.lower(): v for k, v in headers.items()}
    for header, (sev, title) in expected.items():
        if header not in lowered:
            add("security-headers", sev, title,
                f"{header} not present in response headers")
        else:
            add("security-headers", "Info", f"{header} present",
                f"{header}: {lowered[header]}")
    if "server" in lowered:
        add("fingerprint", "Info", "Server header disclosed",
            f"Server: {lowered['server']}")

    # 3. Cookies.
    cookies = headers.get("Set-Cookie")
    if cookies:
        cookie_list = cookies if isinstance(cookies, list) else [cookies]
        for cookie in cookie_list:
            low = cookie.lower()
            missing = [f for f, flag in
                       (("Secure", "secure"), ("HttpOnly", "httponly"),
                        ("SameSite", "samesite")) if flag not in low]
            if missing:
                add("cookies", "Low", "Cookie missing flags",
                    f"{cookie.split(';')[0]} missing: {', '.join(missing)}")
            else:
                add("cookies", "Info", "Cookie flags OK",
                    cookie.split(";")[0])

    # 4. robots.txt
    base = f"{urllib.parse.urlparse(url).scheme}://{urllib.parse.urlparse(url).netloc}"
    rstatus, _rh, rbody, rerr = _fetch(base + "/robots.txt", timeout)
    if rerr is None and rstatus == 200:
        disallow = [l for l in rbody.decode("utf-8", "ignore").splitlines()
                    if l.strip().lower().startswith("disallow:")]
        add("robots", "Info", "robots.txt present",
            f"{len(disallow)} Disallow rules" if disallow else "no Disallow rules")
    elif rstatus == 404:
        add("robots", "Low", "robots.txt missing",
            "No robots.txt — crawlers have no guidance (informational only)")
    else:
        add("robots", "Info", "robots.txt not checked",
            f"robots.txt fetch returned {rstatus or rerr}")

    # 5. TLS basics (https only).
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme == "https":
        host, port = parsed.hostname, parsed.port or 443
        try:
            ctx = ssl.create_default_context()
            with socket.create_connection((host, port), timeout=timeout) as sock:
                with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                    cert = ssock.getpeercert()
                    version = ssock.version()
                    exp = cert.get("notAfter", "?")
                    add("tls", "Info", f"TLS {version} negotiated",
                        f"certificate expires {exp}")
                    if version in ("TLSv1", "TLSv1.1", "SSLv3"):
                        add("tls", "High", f"Outdated TLS version {version}",
                            "TLS 1.2 or higher is required")
                    exp_dt = datetime.strptime(exp, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
                    days = (exp_dt - datetime.now(timezone.utc)).days
                    if days < 0:
                        add("tls", "High", "Certificate expired", f"expired {exp}")
                    elif days < 30:
                        add("tls", "Medium", "Certificate expiring soon",
                            f"expires in {days} days ({exp})")
        except Exception as exc:
            add("tls", "Medium", "TLS check failed", str(exc))
    else:
        add("tls", "Medium", "Plain HTTP (no TLS)",
            "Target uses http:// — traffic is unencrypted; use https:// in production")

    return {"target": url, "redirect_chain": chain, "findings": findings}


# ------------------------------------------------------------------- commands
def cmd_list(skills, args):
    items = sorted(skills.values(), key=lambda s: s["name"])
    if args.domain:
        items = [s for s in items if s["domain"].lower() == args.domain.lower()]
    data = {"count": len(items),
            "skills": [{k: s.get(k) for k in
                        ("name", "description", "domain", "level", "minutes", "tags")}
                       for s in items]}

    def text(d):
        lines = [f"{len(items)} skill(s)"]
        for s in items:
            lines.append(f"  {s['name']:32s} [{s['domain']}] ({s['level']}, ~{s.get('minutes', '?')} min)")
            lines.append(f"      {s['description']}")
        return "\n".join(lines)
    emit(data, args.format, text)
    return 0


def cmd_search(skills, args):
    q = args.query.lower()
    hits = []
    for s in skills.values():
        if args.domain and s["domain"].lower() != args.domain.lower():
            continue
        hay = " ".join([s["name"], s["description"], s["domain"], s["level"],
                        " ".join(s.get("tags", [])),
                        " ".join(str(v) for v in s.get("frameworks", {}).values())])
        if q not in hay.lower():
            continue
        if args.framework and args.framework.lower() not in str(s.get("frameworks", {})).lower():
            continue
        hits.append(s)
    hits.sort(key=lambda s: s["name"])
    data = {"query": args.query, "count": len(hits),
            "skills": [{"name": s["name"], "domain": s["domain"],
                        "level": s["level"], "description": s["description"]}
                       for s in hits]}

    def text(d):
        if not hits:
            return f"No skills match '{args.query}'."
        lines = [f"{len(hits)} match(es) for '{args.query}':"]
        for s in hits:
            lines.append(f"  {s['name']:32s} [{s['domain']}] — {s['description']}")
        return "\n".join(lines)
    emit(data, args.format, text)
    return 0


def cmd_show(skills, args):
    s = skills.get(args.name)
    if not s:
        print(f"error: no skill named '{args.name}' (try: skillseeker.py list)", file=sys.stderr)
        return 1
    data = {k: v for k, v in s.items() if k != "file"}
    data["file"] = s["file"]

    def text(d):
        return (f"# {s['name']}\n{s['description']}\n\n"
                f"Domain: {s['domain']} | Level: {s['level']} | "
                f"~{s.get('minutes', '?')} min | Tags: {', '.join(s.get('tags', []))}\n"
                f"Frameworks: {s.get('frameworks', {})}\n\n{s['body']}")
    emit(data, args.format, text)
    return 0


def cmd_run(skills, args):
    ok, reason = check_scope(args.url, args.allow)
    if not ok:
        print(f"SCOPE DENIED: {reason}", file=sys.stderr)
        return 2
    result = run_checks(args.url, timeout=args.timeout)
    result["disclaimer"] = DISCLAIMER
    counts = {}
    for f in result["findings"]:
        counts[f["severity"]] = counts.get(f["severity"], 0) + 1
    result["summary"] = counts

    def text(d):
        lines = [f"SkillSeeker run — {args.url}",
                 f"Findings: {sum(counts.values())} " +
                 ", ".join(f"{v} {k}" for k, v in sorted(counts.items()))]
        for f in result["findings"]:
            lines.append(f"  [{f['severity']:6s}] {f['title']} — {f['detail']}")
        lines.append(DISCLAIMER)
        return "\n".join(lines)
    emit(result, args.format, text)
    return 0


def cmd_learn(skills, args):
    done = load_progress()
    if args.reset:
        save_progress(set())
        print("Learning progress reset.")
        return 0
    if args.done:
        if args.done not in skills:
            print(f"error: no skill named '{args.done}'", file=sys.stderr)
            return 1
        done.add(args.done)
        save_progress(done)
        print(f"Marked done: {args.done} ({len(done)}/{len(PATH_ORDER)} complete)")
        return 0
    remaining = [n for n in PATH_ORDER if n not in done]
    data = {"total": len(PATH_ORDER), "done": len(done),
            "remaining": len(remaining),
            "next": remaining[0] if remaining else None,
            "phases": [{"phase": ph,
                        "skills": [{"name": n, "done": n in done,
                                    "domain": skills[n]["domain"] if n in skills else "?"}
                                   for n in names]}
                       for ph, names in LEARNING_PATH]}

    def text(d):
        lines = [f"CEH learning path — {len(done)}/{len(PATH_ORDER)} skills done"]
        for ph, names in LEARNING_PATH:
            lines.append(ph)
            for n in names:
                mark = "[x]" if n in done else "[ ]"
                dom = skills[n]["domain"] if n in skills else "?"
                lines.append(f"  {mark} {n:32s} {dom}")
        if remaining:
            lines.append(f"Next: {remaining[0]}")
        else:
            lines.append("Path complete — all skills done.")
        return "\n".join(lines)
    if args.next:
        nxt = remaining[0] if remaining else None
        if args.format == "json":
            print(json.dumps({"next": nxt}))
        else:
            print(f"Next skill: {nxt}" if nxt else "Path complete — all skills done.")
        return 0
    emit(data, args.format, text)
    return 0


def cmd_stats(skills, args):
    by_domain, by_level = {}, {}
    for s in skills.values():
        by_domain[s["domain"]] = by_domain.get(s["domain"], 0) + 1
        by_level[s["level"]] = by_level.get(s["level"], 0) + 1
    data = {"total_skills": len(skills), "domains": by_domain,
            "levels": by_level,
            "frameworks_covered": sorted({f for s in skills.values()
                                          for f in s.get("frameworks", {})})}

    def text(d):
        lines = [f"SkillSeeker library — {len(skills)} skills"]
        lines.append("By domain:")
        for k, v in sorted(by_domain.items()):
            lines.append(f"  {k}: {v}")
        lines.append("By level:")
        for k, v in sorted(by_level.items()):
            lines.append(f"  {k}: {v}")
        return "\n".join(lines)
    emit(data, args.format, text)
    return 0


def cmd_validate(skills, args):
    _skills, errors = load_library()
    if errors:
        print(f"validate: {len(errors)} problem(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"validate: OK — {len(skills)} skills, all frontmatter valid, "
          f"names unique and matching filenames.")
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        prog="skillseeker.py",
        description="SkillSeeker — standalone cybersecurity skill-library runner. "
                    + DISCLAIMER)
    p.add_argument("--version", action="version", version=f"SkillSeeker {VERSION}")
    sub = p.add_subparsers(dest="command", required=True)

    for name, help_text in [
            ("list", "List skills in the bundled library"),
            ("search", "Search skills by keyword, domain or framework"),
            ("show", "Show a skill's full steps"),
            ("run", "Run deterministic checks behind the web/API skill family"),
            ("learn", "CEH learning path: ordered guided study"),
            ("stats", "Library statistics"),
            ("validate", "Validate every bundled skill file")]:
        sp = sub.add_parser(name, help=help_text)
        sp.add_argument("--format", choices=["text", "json"], default="text")
        if name == "list":
            sp.add_argument("--domain")
        elif name == "search":
            sp.add_argument("query")
            sp.add_argument("--domain")
            sp.add_argument("--framework", help="e.g. T1190, PR.AC-3, AML.T0047")
        elif name == "show":
            sp.add_argument("name")
        elif name == "run":
            sp.add_argument("url")
            sp.add_argument("--allow", help="authorised host to test (confirms permission)")
            sp.add_argument("--timeout", type=int, default=10)
        elif name == "learn":
            sp.add_argument("--next", action="store_true")
            sp.add_argument("--done", metavar="SKILL")
            sp.add_argument("--reset", action="store_true")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    skills, errors = load_library()
    if errors and args.command != "validate":
        for e in errors:
            print(f"warning: {e}", file=sys.stderr)
    if args.command == "validate":
        return cmd_validate(skills, args)
    handlers = {"list": cmd_list, "search": cmd_search, "show": cmd_show,
                "run": cmd_run, "learn": cmd_learn, "stats": cmd_stats}
    return handlers[args.command](skills, args)


if __name__ == "__main__":
    banner()
    sys.exit(main())
