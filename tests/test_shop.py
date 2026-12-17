import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from shop_assistant.core import analyze, chart_svg, demo_items, label_code
from shop_assistant.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestShop(unittest.TestCase):
    def test_demo_totals(self):
        s = analyze(demo_items())
        self.assertEqual(s["skus"], 8)
        self.assertEqual(s["units"], 487)
        self.assertEqual(s["labels_to_print"], 3)
        self.assertEqual(s["order_lines"], 2)
        self.assertEqual(s["order_units"], 94)
        self.assertEqual(s["order_cost"], 980.0)

    def test_statuses(self):
        by_sku = {e["sku"]: e for e in analyze(demo_items())["items"]}
        self.assertEqual(by_sku["DET-1L"]["status"], "out")
        self.assertEqual(by_sku["CAF-250"]["status"], "low")
        self.assertEqual(by_sku["VEL-12"]["status"], "dead")
        self.assertEqual(by_sku["CHA-50"]["status"], "overstock")
        self.assertEqual(by_sku["ARR-5K"]["status"], "ok")
        self.assertIsNone(by_sku["VEL-12"]["cover_days"])

    def test_reorder_and_promo(self):
        by_sku = {e["sku"]: e for e in analyze(demo_items())["items"]}
        self.assertEqual(by_sku["CAF-250"]["order_qty"], 66)
        self.assertEqual(by_sku["DET-1L"]["order_qty"], 28)
        self.assertEqual(by_sku["CHO-100"]["final_price"], 7.12)
        self.assertTrue(by_sku["CHO-100"]["needs_label"])
        self.assertTrue(by_sku["SAB-90"]["needs_label"])   # price changed
        self.assertFalse(by_sku["ARR-5K"]["needs_label"])

    def test_abc_and_tasks(self):
        s = analyze(demo_items())
        by_sku = {e["sku"]: e for e in s["items"]}
        self.assertEqual(by_sku["CAF-250"]["abc"], "A")
        self.assertEqual(s["tasks"][0]["kind"], "restock")
        self.assertEqual(s["tasks"][0]["sku"], "DET-1L")
        self.assertEqual([t["priority"] for t in s["tasks"]],
                         sorted(t["priority"] for t in s["tasks"]))

    def test_label_code(self):
        code = label_code("CAF-250")
        self.assertEqual(len(code), 13)
        self.assertTrue(code.isdigit())
        self.assertEqual(code, label_code("CAF-250"))  # deterministic
        self.assertNotEqual(code, label_code("ARR-5K"))

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([dict(demo_items()[0]), dict(demo_items()[0])])  # duplicate sku
        with self.assertRaises(ValueError):
            analyze([dict(demo_items()[0], stock=-1)])
        with self.assertRaises(ValueError):
            analyze([dict(demo_items()[0], promo_pct=100)])
        with self.assertRaises(ValueError):
            analyze([{"sku": "", "name": "x"}])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_items()), chart_svg(demo_items()))
        self.assertIn("CAF-250", chart_svg(demo_items()))
        self.assertIn("#eef2ff", chart_svg(demo_items()))  # light indigo

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1298-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        keys = ["title", "subtitle", "strip", "tasks", "analyze", "limits",
                "out", "low", "dead", "overstock", "restock", "label"]
        for key in keys:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z])' + key + r':"', PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg", "12980"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/loja.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["items"])["skus"], 8)


if __name__ == "__main__":
    unittest.main()
