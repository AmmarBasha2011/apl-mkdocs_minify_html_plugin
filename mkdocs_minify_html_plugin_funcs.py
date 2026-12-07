"""مولّد تلقائياً — مكتبة mkdocs_minify_html_plugin لـ APL.

مكتبة mkdocs_minify_html_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_minify_html_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_MINIFY_HTML_PLUGIN_FUNCS = {
    "مكدوكس_مينيفي_هتمل_بلوجين_بلوجين_مينيفي_هتمل_إعداد": "mkdocs_minify_html_plugin.plugin.MinifyHtmlConfig",
    "مكدوكس_مينيفي_هتمل_بلوجين_بلوجين_مينيفي_هتمل_بلوجين": "mkdocs_minify_html_plugin.plugin.MinifyHtmlPlugin",
    "مكدوكس_مينيفي_هتمل_بلوجين_بلوجين_مينيفي_هتمل_بلوجين_عند_إعداد": "mkdocs_minify_html_plugin.plugin.MinifyHtmlPlugin.on_config",
    "مكدوكس_مينيفي_هتمل_بلوجين_بلوجين_مينيفي_هتمل_بلوجين_عند_بوست_باج": "mkdocs_minify_html_plugin.plugin.MinifyHtmlPlugin.on_post_page",
    "مكدوكس_مينيفي_هتمل_بلوجين_بلوجين_مينيفي_هتمل_بلوجين_عند_بوست_تيمبلات": "mkdocs_minify_html_plugin.plugin.MinifyHtmlPlugin.on_post_template",
}

MKDOCS_MINIFY_HTML_PLUGIN_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_minify_html_plugin', 'mkdocs_minify_html_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_minify_html_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_MINIFY_HTML_PLUGIN_HELP = [
    "# mkdocs_minify_html_plugin - مكتبة mkdocs_minify_html_plugin للغة APL",
]

_MKDOCS_MINIFY_HTML_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_minify_html_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_MINIFY_HTML_PLUGIN_CONSTS:
        return MKDOCS_MINIFY_HTML_PLUGIN_CONSTS[word]
    if word in MKDOCS_MINIFY_HTML_PLUGIN_FUNCS:
        return MKDOCS_MINIFY_HTML_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_MINIFY_HTML_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_MINIFY_HTML_PLUGIN_TOKEN.sub(_mkdocs_minify_html_plugin_replace, text)
