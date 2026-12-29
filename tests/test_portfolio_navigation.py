"""Regression checks for the public portfolio's featured work and navigation."""
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
GITHUB="https://github.com/HarshRana2002/finance-ai-investment-research-lab/blob/main/"
LIVE="https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html"

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        if tag=="a":
            self.links.append(dict(attrs).get("href",""))

class PortfolioNavigation(unittest.TestCase):
    def setUp(self):
        self.dashboard=(ROOT/"reports/index.html").read_text(encoding="utf-8")
    def test_featured_work_is_first_and_exact(self):
        featured=self.dashboard.split('id="featured-heading"',1)[1].split('id="experiments-heading"',1)[0]
        self.assertEqual(re.findall(r'<strong class="title">(.*?)</strong>',featured),
                         ["Microsoft cash-flow brief","S&amp;P Global brief","Microsoft versus Apple"])
        self.assertIn(GITHUB+"docs/MSFT-Research-Brief.md",featured)
        self.assertIn(GITHUB+"docs/SPGI-Research-Brief.md",featured)
        self.assertIn('href="Tech-Peer-Comparison.html"',featured)
    def test_other_models_and_markdown_destinations(self):
        experiments=self.dashboard.split('id="experiments-heading"',1)[1].split('aria-label="Project resources"',1)[0]
        self.assertNotIn('href="Tech-Peer-Comparison.html"',experiments)
        for report in ["msft.html","MSFT-Bridge.html","MSFT-Cash-Flow.html","MSFT-Operating-Cash-Bridge.html",
                       "MSFT-Financial-Health.html","Order-Book-Simulator.html","MSFT-Capital-Returns.html",
                       "Financial-Data-Snapshot.html","DCF-Valuation-Sandbox.html","Portfolio-Risk-Simulator.html",
                       "Tail-Risk-Lab.html","Strategy-Backtest-Lab.html","Strategy-Robustness-Lab.html",
                       "Research-Evidence-Assistant.html","Historical-Strategy-Demo.html"]:
            self.assertIn(f'href="{report}"',experiments)
        p=LinkParser();p.feed(self.dashboard)
        self.assertTrue(any(link.endswith(".md") for link in p.links))
        for link in p.links:
            if link.endswith(".md"):
                self.assertTrue(link.startswith(GITHUB),link)
                self.assertTrue((ROOT/link[len(GITHUB):]).is_file(),link)
    def test_readme_leads_with_live_dashboard_and_attribution(self):
        readme=(ROOT/"README.md").read_text(encoding="utf-8")
        self.assertIn(LIVE,readme.splitlines()[2])
        self.assertIn("AI-assisted",readme)
        self.assertIn("AI-assisted",self.dashboard)

if __name__=="__main__":
    unittest.main()
