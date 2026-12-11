"""Checks that results/summary.json is valid and docs/index.html loads nothing external."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")

# The only external URLs allowed on the page: the cited 2026 sources.
CITED_SOURCES = {
    "https://www.knowbe4.com/press/knowbe4-research-finds-86-of-phishing-attacks-are-ai-driven",
    "https://www.ncsc.gov.uk/collection/annual-review-2026/understanding-threat/ai-impact-cyber-threat",
    "https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027",
    "https://arxiv.org/abs/2509.01791",
    "https://arxiv.org/abs/2407.20361",
}
# The page's own address (canonical link and preview image) is not a third party.
OWN_SITE = "https://itsashutoshpsingh.github.io/portfolio/"


class SummaryJson(unittest.TestCase):
    def test_schema(self):
        data = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data), {"project", "headline", "metrics", "charts"})
        self.assertEqual(data["project"], "adaptive-phishing-detection-research")
        self.assertIsInstance(data["headline"], str)
        self.assertTrue(data["headline"].strip())
        self.assertGreater(len(data["metrics"]), 0)
        for m in data["metrics"]:
            self.assertEqual(set(m), {"label", "value"})
            self.assertTrue(isinstance(m["label"], str) and m["label"][0].isupper())
            self.assertTrue(isinstance(m["value"], str) and m["value"])
        self.assertEqual(data["charts"], [])


class Page(unittest.TestCase):
    def test_only_cited_external_urls(self):
        urls = {u for u in re.findall(r"""(?:https?:)?//[^\s"'<>)]+""", PAGE) if not u.startswith(OWN_SITE)}
        # Inline SVG needs no xmlns, so any other URL (CDN, font, tracker) is a failure.
        self.assertEqual(urls - CITED_SOURCES, set())
        self.assertEqual(CITED_SOURCES - urls, set(), "every cited source should be linked")

    def test_no_external_resources(self):
        for attr in re.findall(r"""\b(?:src|href)\s*=\s*["']([^"']+)""", PAGE):
            if attr.startswith(("http:", "https:", "//")) and not attr.startswith(OWN_SITE):
                self.assertIn(attr, CITED_SOURCES)
        self.assertNotRegex(PAGE, r"<script\b")
        self.assertNotRegex(PAGE, r"@import")

    def test_size(self):
        self.assertLess(len(PAGE.encode("utf-8")), 200 * 1024)


if __name__ == "__main__":
    unittest.main()
