#!/usr/bin/env python3
"""Tests for SkillSeeker. Run: python -m unittest test_skillseeker -v"""
import io
import json
import os
import re
import sys
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import skillseeker as ss

SKILLS = ss.load_library()[0]


class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/robots.txt":
            body = b"User-agent: *\nDisallow: /admin/\n"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "/")
            self.end_headers()
            return
        body = b"<html><body>lab</body></html>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Set-Cookie", "session=abc123; Path=/")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def run_cli(*argv, env=None):
    """Run main() capturing stdout; returns (exit_code, stdout_text)."""
    old_env = dict(os.environ)
    if env:
        os.environ.update(env)
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            code = ss.main(list(argv))
    except SystemExit as exc:
        code = exc.code or 0
    finally:
        os.environ.clear()
        os.environ.update(old_env)
    return code, buf.getvalue()


class TestFrontmatter(unittest.TestCase):
    def test_valid_parse(self):
        fm, body = ss.parse_frontmatter(
            "---\nname: demo\ndescription: d\ndomain: Web\nlevel: beginner\n"
            "minutes: 10\ntags: [a, b]\nframeworks:\n  attack: [T1190]\n  csf: [PR.AC-3]\n---\n# Body\n")
        self.assertEqual(fm["name"], "demo")
        self.assertEqual(fm["tags"], ["a", "b"])
        self.assertEqual(fm["frameworks"]["attack"], ["T1190"])
        self.assertEqual(fm["minutes"], "10")
        self.assertIn("Body", body)

    def test_missing_delimiter(self):
        with self.assertRaises(ValueError):
            ss.parse_frontmatter("no frontmatter here")

    def test_unterminated(self):
        with self.assertRaises(ValueError):
            ss.parse_frontmatter("---\nname: x\n")

    def test_block_list(self):
        fm, _ = ss.parse_frontmatter(
            "---\nname: x\ndescription: d\ndomain: D\nlevel: beginner\ntags:\n- a\n- b\n---\nbody\n")
        self.assertEqual(fm["tags"], ["a", "b"])


class TestLibrary(unittest.TestCase):
    def test_count(self):
        self.assertEqual(len(SKILLS), 24)

    def test_no_load_errors(self):
        _, errors = ss.load_library()
        self.assertEqual(errors, [])

    def test_required_fields(self):
        for name, s in SKILLS.items():
            for f in ss.REQUIRED_FIELDS:
                self.assertTrue(s.get(f), f"{name} missing {f}")

    def test_filenames_match_names(self):
        for name, s in SKILLS.items():
            self.assertEqual(s["file"], name + ".md")

    def test_domains_covered(self):
        domains = {s["domain"] for s in SKILLS.values()}
        for expected in ("Web Application Security", "Cloud Security",
                         "SOC Operations", "Digital Forensics", "Mobile Security",
                         "Network Security", "AI Security", "API Security"):
            self.assertIn(expected, domains)
        self.assertGreaterEqual(len(domains), 8)

    def test_every_skill_has_steps(self):
        for name, s in SKILLS.items():
            steps = [l for l in s["body"].splitlines()
                     if re.match(r"^\d+\.\s", l.strip())]
            self.assertGreaterEqual(len(steps), 5, f"{name} has too few steps")

    def test_every_skill_has_frameworks(self):
        for name, s in SKILLS.items():
            self.assertIn("frameworks", s, name)
            self.assertTrue(s["frameworks"], name)

    def test_learning_path_covers_all_skills(self):
        self.assertEqual(sorted(ss.PATH_ORDER), sorted(SKILLS))
        self.assertEqual(len(ss.PATH_ORDER), len(set(ss.PATH_ORDER)))


class TestCommands(unittest.TestCase):
    def test_list_text(self):
        code, out = run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("24 skill(s)", out)
        self.assertIn("web-security-headers", out)

    def test_list_json(self):
        code, out = run_cli("list", "--format", "json")
        data = json.loads(out)
        self.assertEqual(data["count"], 24)
        self.assertEqual(len(data["skills"]), 24)

    def test_list_domain_filter(self):
        code, out = run_cli("list", "--domain", "AI Security")
        self.assertEqual(code, 0)
        self.assertIn("llm-prompt-injection", out)
        self.assertNotIn("web-security-headers", out)

    def test_search_keyword(self):
        code, out = run_cli("search", "phishing")
        self.assertEqual(code, 0)
        self.assertIn("phishing-email-analysis", out)

    def test_search_no_match(self):
        code, out = run_cli("search", "zzzznothing")
        self.assertEqual(code, 0)
        self.assertIn("No skills match", out)

    def test_search_json(self):
        code, out = run_cli("search", "tls", "--format", "json")
        data = json.loads(out)
        self.assertGreaterEqual(data["count"], 1)
        self.assertTrue(any(s["name"] == "tls-basics" for s in data["skills"]))

    def test_search_framework_filter(self):
        code, out = run_cli("search", "injection", "--framework", "T1190")
        self.assertEqual(code, 0)
        self.assertIn("sql-injection-triage", out)
        self.assertNotIn("llm-prompt-injection", out)

    def test_show_text(self):
        code, out = run_cli("show", "tls-basics")
        self.assertEqual(code, 0)
        self.assertIn("## Steps", out)
        self.assertIn("TLS", out)

    def test_show_json(self):
        code, out = run_cli("show", "tls-basics", "--format", "json")
        data = json.loads(out)
        self.assertEqual(data["name"], "tls-basics")
        self.assertIn("body", data)

    def test_show_unknown(self):
        code, out = run_cli("show", "no-such-skill")
        self.assertEqual(code, 1)

    def test_stats(self):
        code, out = run_cli("stats")
        self.assertEqual(code, 0)
        self.assertIn("24 skills", out)
        self.assertIn("AI Security", out)

    def test_stats_json(self):
        code, out = run_cli("stats", "--format", "json")
        data = json.loads(out)
        self.assertEqual(data["total_skills"], 24)
        self.assertIn("AI Security", data["domains"])

    def test_validate(self):
        code, out = run_cli("validate")
        self.assertEqual(code, 0)
        self.assertIn("OK", out)


class TestScope(unittest.TestCase):
    def test_localhost_allowed(self):
        ok, _ = ss.check_scope("http://127.0.0.1:8080/", None)
        self.assertTrue(ok)

    def test_localhost_name_allowed(self):
        ok, _ = ss.check_scope("http://localhost/", None)
        self.assertTrue(ok)

    def test_public_denied_by_default(self):
        ok, reason = ss.check_scope("https://example.com/", None)
        self.assertFalse(ok)
        self.assertIn("SCOPE", reason.upper() + " SCOPE")

    def test_public_allowed_with_allow(self):
        ok, _ = ss.check_scope("https://example.com/", "example.com")
        self.assertTrue(ok)

    def test_bad_scheme(self):
        ok, _ = ss.check_scope("ftp://example.com/", None)
        self.assertFalse(ok)

    def test_run_public_denied_exit2(self):
        code, _out = run_cli("run", "https://example.com/")
        self.assertEqual(code, 2)


class TestRunChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), LabHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def base(self):
        return f"http://127.0.0.1:{self.port}/"

    def test_run_finds_missing_hsts_and_csp(self):
        result = ss.run_checks(self.base())
        titles = [f["title"] for f in result["findings"]]
        self.assertIn("Missing Strict-Transport-Security (HSTS)", titles)
        self.assertIn("Missing Content-Security-Policy", titles)

    def test_run_notes_present_headers(self):
        result = ss.run_checks(self.base())
        titles = [f["title"] for f in result["findings"]]
        self.assertIn("x-frame-options present", titles)
        self.assertIn("x-content-type-options present", titles)

    def test_run_cookie_flags(self):
        result = ss.run_checks(self.base())
        cookie = [f for f in result["findings"] if f["check"] == "cookies"]
        self.assertTrue(cookie)
        self.assertIn("Secure", cookie[0]["detail"])

    def test_run_robots(self):
        result = ss.run_checks(self.base())
        robots = [f for f in result["findings"] if f["check"] == "robots"]
        self.assertTrue(robots)
        self.assertIn("present", robots[0]["title"])

    def test_run_plain_http_flagged(self):
        result = ss.run_checks(self.base())
        tls = [f for f in result["findings"] if f["check"] == "tls"]
        self.assertTrue(any(f["title"] == "Plain HTTP (no TLS)" for f in tls))

    def test_run_redirect_chain(self):
        result = ss.run_checks(self.base() + "redirect")
        self.assertGreaterEqual(len(result["redirect_chain"]), 2)
        self.assertTrue(any(f["title"].startswith("Redirect chain") for f in result["findings"]))

    def test_run_unreachable(self):
        result = ss.run_checks("http://127.0.0.1:1/")
        self.assertTrue(any(f["title"] == "Target unreachable" for f in result["findings"]))

    def test_cli_run_json(self):
        code, out = run_cli("run", self.base(), "--format", "json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["target"], self.base())
        self.assertIn("summary", data)
        self.assertIn("AUTHORIZED USE ONLY", data["disclaimer"])
        self.assertGreater(len(data["findings"]), 0)

    def test_cli_run_text_has_disclaimer(self):
        code, out = run_cli("run", self.base())
        self.assertEqual(code, 0)
        self.assertIn("AUTHORIZED USE ONLY", out)


class TestLearn(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.tmp.close()
        self.env = {"SKILLSEEKER_PROGRESS_FILE": self.tmp.name}

    def tearDown(self):
        os.unlink(self.tmp.name)

    def test_path_lists_all_phases(self):
        code, out = run_cli("learn", env=self.env)
        self.assertEqual(code, 0)
        self.assertIn("Phase 1", out)
        self.assertIn("Phase 6", out)
        self.assertIn("0/24 skills done", out)

    def test_next_then_done(self):
        code, out = run_cli("learn", "--next", env=self.env)
        self.assertIn("password-policy-review", out)
        code, out = run_cli("learn", "--done", "password-policy-review", env=self.env)
        self.assertEqual(code, 0)
        self.assertIn("1/24", out)
        code, out = run_cli("learn", "--next", env=self.env)
        self.assertIn("tls-basics", out)

    def test_done_unknown_skill(self):
        code, _ = run_cli("learn", "--done", "nope", env=self.env)
        self.assertEqual(code, 1)

    def test_reset(self):
        run_cli("learn", "--done", "tls-basics", env=self.env)
        code, out = run_cli("learn", "--reset", env=self.env)
        self.assertEqual(code, 0)
        code, out = run_cli("learn", "--next", env=self.env)
        self.assertIn("password-policy-review", out)

    def test_learn_json(self):
        code, out = run_cli("learn", "--format", "json", env=self.env)
        data = json.loads(out)
        self.assertEqual(data["total"], 24)
        self.assertEqual(data["next"], "password-policy-review")


class TestDisclaimer(unittest.TestCase):
    def test_disclaimer_constant(self):
        self.assertIn("AUTHORIZED USE ONLY", ss.DISCLAIMER)
        self.assertIn("only test systems you own", ss.DISCLAIMER)


if __name__ == "__main__":
    unittest.main()
