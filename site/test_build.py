import unittest

import build

ROW = ["1,7 M€", "Levés", "En 2021"]


def stats(kind, lang):
    return build.stats_html({"rows": [ROW + [kind]]}, lang)


class Figures(unittest.TestCase):
    def test_each_kind_is_written_above_its_figure(self):
        for kind, fr, en in (("notre travail", "Notre travail", "Our work"), ("volume", "Volume", "Volume"),
                             ("croissance du client", "Croissance du client", "Client's growth")):
            self.assertIn(f'<p class="stat__kind">{fr}</p><p class="stat__figure">', stats(kind, "fr"))
            self.assertIn(f'<p class="stat__kind">{en}</p><p class="stat__figure">', stats(kind, "en"))

    def test_unknown_kind_is_a_problem(self):
        page = {"src": "fr/x.md", "placeholders": [], "hero": [], "sections": [{"title": "T", "blocks": [
            {"t": "table", "head": ["Repère", "Légende", "Détail", "Nature"], "rows": [ROW + ["croissance client"]]}]}]}
        self.assertTrue(any("nature de chiffre inconnue : croissance client" in p for p in build.check(page, "", set())))

    def test_unknown_kind_is_never_shown_as_our_work(self):
        tile = stats("croissance client", "fr")
        self.assertNotIn("stat--work", tile)
        self.assertNotIn("Notre travail", tile)


class Ecommerce(unittest.TestCase):
    def test_never_breaks(self):
        nb = '<span class="nb">e-commerce</span>'
        self.assertIn(nb, build.inline("votre e-commerce", "fr"))
        self.assertIn(nb, build.quote_html({"lines": ["Notre e-commerce"], "by": "Ada, CTO"}))
        self.assertEqual(build.inline("[E-commerce](/e-commerce)", "fr"),
                         '<a href="/e-commerce"><span class="nb">E-commerce</span></a>')

    def test_leaves_longer_words_alone(self):
        self.assertEqual(build.keep_together("pré-e-commerce, e-commerce-plus"), "pré-e-commerce, e-commerce-plus")


class Labels(unittest.TestCase):
    def test_breadcrumb_follows_the_language(self):
        for lang, label in (("fr", "Fil d&#x27;Ariane"), ("en", "Breadcrumb")):
            src = build.CONTENT / lang / "saas.md"
            self.assertIn(f'aria-label="{label}"', build.crumb_html(build.load(src, lang)))

    def test_footer_follows_the_language(self):
        for lang, label in (("fr", "Pied de page"), ("en", "Footer")):
            page = build.load(build.CONTENT / lang / "saas.md", lang)
            self.assertIn(f'<nav aria-label="{label}">', build.page_html(page, page, None, None))


if __name__ == "__main__":
    unittest.main()
