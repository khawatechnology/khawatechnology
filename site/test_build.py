import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import build

ROW = ["1,7 M€", "Levés", "En 2021"]


def stats(kind, lang):
    return build.stats_html({"rows": [ROW + [kind]]}, lang)


class Figures(unittest.TestCase):
    def test_each_kind_is_written_above_its_figure(self):
        for kind, fr, en in (("coûts", "Réduction des coûts", "Lower costs"), ("volume", "Volume", "Volume"),
                             ("croissance du client", "Croissance du client", "Client's growth")):
            self.assertIn(f'<p class="stat__kind">{fr}</p><p class="stat__figure">', stats(kind, "fr"))
            self.assertIn(f'<p class="stat__kind">{en}</p><p class="stat__figure">', stats(kind, "en"))

    def test_unknown_kind_is_a_problem(self):
        page = {"src": "fr/x.md", "placeholders": [], "hero": [], "sections": [{"title": "T", "blocks": [
            {"t": "table", "head": ["Repère", "Légende", "Détail", "Nature"], "rows": [ROW + ["croissance client"]]}]}]}
        self.assertIn("fr/x.md · nature de chiffre inconnue : croissance client (1,7 M€)", build.check(page, "", set()))

    def test_missing_kind_names_the_figure(self):
        page = {"src": "fr/x.md", "placeholders": [], "hero": [
            {"t": "table", "head": ["Repère", "Légende", "Détail"], "rows": [ROW]}], "sections": []}
        self.assertIn("fr/x.md · nature de chiffre inconnue : aucune (1,7 M€)", build.check(page, "", set()))

    def test_unknown_kind_is_never_shown_as_our_work(self):
        tile = stats("croissance client", "fr")
        self.assertNotIn("stat--work", tile)
        self.assertNotIn("stat__kind", tile)

    def test_only_what_our_work_changed_looks_like_our_work(self):
        for kind in build.KINDS:
            ours = kind not in ("volume", "croissance du client")
            self.assertEqual("stat--work" in stats(kind, "fr"), ours, kind)


class Steps(unittest.TestCase):
    def test_each_step_draws_as_many_mountains_as_its_number(self):
        summit, right, middle, foot, left = range(5)
        for step, drawn in ((1, {middle, foot}), (2, {left, right}), (3, {left, middle, foot, right}), (4, set(range(5)))):
            strokes = re.findall(r'<path class="(on|off)"', build.step_mark(step))
            self.assertEqual(strokes, ["on" if k in drawn else "off" for k in range(5)] * 2)

    def test_the_number_stands_between_the_mountain_and_its_reflection(self):
        mark = build.step_mark(4)
        parts = [mark.index(path) for half in ("summit", "reflection") for path in re.findall(r' d="([^"]+)"', build.brand_svg(half))]
        self.assertEqual(parts, sorted(parts))
        self.assertIn(">4</text>", mark)

    def test_each_step_has_its_number_inside_the_mountain(self):
        page = build.load(build.CONTENT / "fr" / "accueil.md", "fr")
        section = next(s for s in page["sections"] if s["title"] == "Comment nous travaillons")
        markup = build.section_html(section, "fr", True)
        self.assertIn('<ol class="steps" role="list">', markup)
        self.assertEqual(re.findall(r'<svg class="steps__mark"[^>]*aria-hidden="true">.*?<text[^>]*>(\d)</text></svg>', markup),
                         ["1", "2", "3", "4"])


class Columns(unittest.TestCase):
    def test_four_use_cases_make_two_rows_of_two(self):
        page = build.load(build.CONTENT / "fr" / "automatisation-ia.md", "fr")
        section = next(s for s in page["sections"] if "use-case-grid" in build.components(s["blocks"]))
        self.assertIn('<div class="cards cards--2 cards--use">', build.section_html(section, "fr", False))


class Ecommerce(unittest.TestCase):
    def test_never_breaks(self):
        nb = '<span class="nb">e-commerce</span>'
        self.assertIn(nb, build.inline("votre e-commerce", "fr"))
        self.assertIn(nb, build.quote_html({"lines": ["Notre e-commerce"], "by": "Ada, CTO"}))
        self.assertEqual(build.inline("[E-commerce](/e-commerce)", "fr"),
                         '<a href="/e-commerce"><span class="nb">E-commerce</span></a>')

    def test_never_breaks_in_the_breadcrumb_the_menu_and_the_footer(self):
        nb = '<span class="nb">E-commerce</span>'
        page = build.load(build.CONTENT / "fr" / "e-commerce.md", "fr")
        self.assertIn(f'<span aria-current="page">{nb}</span>', build.crumb_html(page))
        self.assertIn(f'aria-current="page">{nb}</a>', build.nav_html(page, page))
        with mock.patch.dict(build.UI["fr"], identity="E-commerce et SaaS"):
            self.assertIn(f'<p class="footer__id">{nb} et SaaS</p>', build.page_html(page, page, None, None))

    def test_related_words_never_break(self):
        self.assertIn('<span class="nb">e-commerçants</span>', build.inline("des e-commerçants", "fr"))

    def test_leaves_longer_words_alone(self):
        self.assertEqual(build.keep_together("pré-e-commerce, e-commerce-plus"), "pré-e-commerce, e-commerce-plus")


class Labels(unittest.TestCase):
    def test_breadcrumb_follows_the_language(self):
        for lang, label in (("fr", "Fil d&#x27;Ariane"), ("en", "Breadcrumb")):
            src = build.CONTENT / lang / "saas.md"
            self.assertIn(f'aria-label="{label}"', build.crumb_html(build.load(src, lang)))

    def test_menu_comes_right_after_its_button(self):
        page = build.load(build.CONTENT / "fr" / "saas.md", "fr")
        header = build.nav_html(page, page)
        self.assertLess(header.index('class="burger"'), header.index('id="nav"'))
        self.assertLess(header.index('id="nav"'), header.index('class="btn'))

    def test_footer_follows_the_language(self):
        for lang, label in (("fr", "Pied de page"), ("en", "Footer")):
            page = build.load(build.CONTENT / lang / "saas.md", lang)
            self.assertIn(f'<nav aria-label="{label}">', build.page_html(page, page, None, None))

    def test_case_links_name_their_client(self):
        for lang, name, label in (("fr", "accueil.md", "L&#x27;étude de cas\u00a0: OR DU MONDE"),
                                  ("en", "home.md", "The case study: OR DU MONDE")):
            home = build.main_html(build.load(build.CONTENT / lang / name, lang))
            self.assertIn(f'aria-label="{label}"', home)
            self.assertEqual(home.count("aria-label="), 3)

    def test_technology_lists_are_announced_as_lists(self):
        page = build.load(build.CONTENT / "fr" / "realisations" / "or-du-monde.md", "fr")
        self.assertIn('<ul class="tags" role="list">', build.main_html(page))


class Brand(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def load(lang, name):
            return build.main_html(build.load(build.CONTENT / lang / name, lang))

        cls.homes, cls.inner = [load("fr", "accueil.md"), load("en", "home.md")], load("fr", "saas.md")

    def test_mountain_opens_and_closes_the_home_page_only(self):
        for home in self.homes:
            self.assertEqual([home.count(c) for c in ('class="ridge"', 'class="sun"', 'class="refl"')], [1, 1, 1])
            self.assertLess(home.index('class="ridge"'), home.index('class="refl"'))
        for name in ("ridge", "sun", "refl"):
            self.assertNotIn(f'class="{name}"', self.inner)

    def test_header_logo_has_a_name_and_no_gold_summit(self):
        logo = build.brand_svg("logo")
        self.assertIn('aria-label="Khawa Technology"', logo)
        self.assertNotIn('class="sun"', logo)

    def test_large_halves_are_decorative(self):
        for name in ("summit", "reflection"):
            self.assertIn('aria-hidden="true"', build.brand_svg(name))


class Catalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = [build.load(p, "fr") for p in sorted((build.CONTENT / "fr").rglob("*.md"))]

    def without(self, name):
        return tuple(entry for entry in build.CATALOGUE if name not in entry[0])

    def test_every_component_of_the_copy_is_in_the_catalogue(self):
        self.assertEqual(list(build.check_components(self.pages)), [])

    def test_a_component_missing_from_the_catalogue_is_a_problem(self):
        with mock.patch.object(build, "CATALOGUE", self.without("tag-list")):
            self.assertTrue(any("composant absent du catalogue : tag-list" in p for p in build.check_components(self.pages)))

    def test_a_lost_sample_is_a_problem_and_does_not_crash(self):
        with mock.patch.object(build, "CATALOGUE", ((("callout",), "Encadré", "accueil.md", "Titre disparu"),)):
            self.assertTrue(any("exemple introuvable : accueil.md · Titre disparu" in p
                                for p in build.check_components(self.pages)))
            build.components_html(self.pages)

    def test_a_lost_opening_has_a_clear_message(self):
        with mock.patch.object(build, "CATALOGUE", ((("case-hero",), "Ouverture", "accueil.md", None),)):
            self.assertIn("Exemple introuvable : ouverture", build.components_html(self.pages))

    def test_colours_are_those_of_the_stylesheet(self):
        root = re.search(r":root {(.*?)}", (build.STATIC / "site.css").read_text(), re.S).group(1)
        tokens = {name: value.upper() for name, value in re.findall(r"--([a-z-]+): (#[0-9a-f]{6});", root)}
        tokens.pop("paper")
        self.assertEqual({name: value for name, value, _ in build.COLOURS}, tokens)

    def test_type_samples_take_their_size_from_the_stylesheet(self):
        preview = (build.PREVIEW / "preview.css").read_text()
        for selector, token in ((".scale h1", "page-title"), (".scale h3", "card-title"), (".scale .lead", "lead")):
            self.assertIn(f"{selector} {{\n  font-size: var(--{token}-size);", preview)

    def test_a_sample_without_its_component_is_a_problem(self):
        with mock.patch.object(build, "CATALOGUE", ((("tag-list",), "Technologies", "accueil.md", "Votre projet"),)):
            self.assertTrue(any("exemple introuvable : accueil.md · Votre projet" in p
                                for p in build.check_components(self.pages)))

    def test_the_page_shows_each_entry_and_what_is_not_built(self):
        page = build.components_html(self.pages)
        for names, label, src, _ in build.CATALOGUE:
            self.assertIn(label, page)
            self.assertIn(src, page)
        for name in build.NOT_BUILT:
            self.assertIn(name, page)

    def test_every_link_of_the_menu_has_its_target(self):
        page = build.components_html(self.pages)
        targets = re.findall(r'<a href="#([a-z0-9-]+)"', page)
        self.assertEqual(len(targets), len(build.CATALOGUE))
        for target in targets:
            self.assertEqual(page.count(f'id="{target}"'), 1, target)

    def test_the_form_cannot_be_sent_from_the_page(self):
        page = build.components_html(self.pages)
        self.assertIn("<fieldset disabled>", page)
        self.assertNotIn(build.FORM_ACTION, page)


class Output(unittest.TestCase):
    """Runs on a copy of the content without its placeholders: a draft must not fail these tests."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.content, self.out = Path(folder.name) / "content", Path(folder.name) / "out"
        shutil.copytree(build.CONTENT, self.content)
        for path in self.content.rglob("*.md"):
            path.write_text(build.PLACEHOLDER.sub("texte", path.read_text()))

    def build(self, final, **changes):
        with mock.patch.multiple(build, FINAL=final, CONTENT=self.content, DIST=self.out, PUBLIC=self.out, **changes):
            return build.build()[1]

    def test_components_page_is_in_the_preview_only(self):
        for final in (False, True):
            self.assertEqual(self.build(final), [])
            self.assertEqual((self.out / "composants/index.html").exists(), not final)
            self.assertNotIn("composants", (self.out / "sitemap.xml").read_text())

    def test_ids_are_unique_on_the_components_page(self):
        self.build(False)
        ids = re.findall(r' id="([^"]+)"', (self.out / "composants/index.html").read_text())
        self.assertEqual(sorted(ids), sorted(set(ids)))

    def test_final_writes_nothing_when_a_component_is_unknown(self):
        problems = self.build(True, CATALOGUE=build.CATALOGUE[:-2])
        self.assertTrue(problems)
        self.assertTrue(all("composant absent du catalogue : cta-banner" in p for p in problems), problems)
        self.assertFalse(self.out.exists())

    def test_final_writes_nothing_while_a_placeholder_remains(self):
        page = self.content / "fr" / "saas.md"
        page.write_text(page.read_text() + "\n[à compléter : un chiffre]\n")
        self.assertIn("fr/saas.md · repère à compléter : [à compléter : un chiffre]", self.build(True))
        self.assertFalse(self.out.exists())

    def test_error_pages_are_the_files_netlify_serves_for_an_unknown_address(self):
        self.assertEqual(self.build(True), [])
        for path, home in (("404.html", "/en/"), ("en/404.html", "/")):
            page = (self.out / path).read_text()
            self.assertIn('<meta name="robots" content="noindex', page)
            self.assertIn(f'<a class="lang" href="{home}"', page)
            for tag in ('rel="canonical"', 'rel="alternate"', "og:url", "application/ld+json", 'class="crumb"'):
                self.assertNotIn(tag, page)
        self.assertNotIn("404", (self.out / "sitemap.xml").read_text())
        self.assertNotIn("noindex", (self.out / "index.html").read_text())
        self.assertIn('rel="canonical"', (self.out / "index.html").read_text())

    def test_error_pages_open_from_the_review_list(self):
        self.assertEqual(self.build(False), [])
        self.assertIn('href="/en/404"', (self.out / "relecture/index.html").read_text())
        self.assertTrue((self.out / "en/404/index.html").exists())

    def test_a_redirect_to_a_missing_file_is_a_problem(self):
        rules = self.content / "_redirects"
        rules.write_text("/en/*  /en/404.html  404\n/old  /nowhere.html  301\n")
        self.assertEqual(self.build(True, REDIRECTS=rules), ["_redirects · redirection sans page : /nowhere.html"])

    def test_every_icon_of_the_head_is_written(self):
        self.build(True)
        icons = re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]* href="/([^"]+)"', (self.out / "index.html").read_text())
        self.assertEqual(len(icons), 4)
        for icon in icons:
            self.assertTrue((self.out / icon).exists(), icon)


if __name__ == "__main__":
    unittest.main()
