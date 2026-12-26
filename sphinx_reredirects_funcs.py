"""مولّد تلقائياً — مكتبة sphinx_reredirects لـ APL.

مكتبة sphinx_reredirects للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_reredirects، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_REREDIRECTS_FUNCS = {
    "مكتبة_ريريديريكتس": "sphinx_reredirects.Reredirects",
    "مكتبة_ريريديريكتس_إنشاء_ريديريكتس": "sphinx_reredirects.Reredirects.create_redirects",
    "مكتبة_ريريديريكتس_جراب_ريديريكتس": "sphinx_reredirects.Reredirects.grab_redirects",
    "مكتبة_ريريديريكتس_دوكنام_اوت_مسار": "sphinx_reredirects.Reredirects.docname_out_path",
    "مكتبة_سيتوب": "sphinx_reredirects.setup",
    "مكتبة_كوليكت_ريديريكتس_فور_لينكتشيك": "sphinx_reredirects.collect_redirects_for_linkcheck",
    "مكتبة_ينيت": "sphinx_reredirects.init",
}

SPHINX_REREDIRECTS_CONSTS = {
    "مكتبة_SEP": "sphinx_reredirects.SEP",
    "مكتبة_خيار_تيمبلات_FILE": "sphinx_reredirects.OPTION_TEMPLATE_FILE",
    "مكتبة_خيار_ريديريكتس": "sphinx_reredirects.OPTION_REDIRECTS",
    "مكتبة_ريديريكت_FILE_افتراضي_تيمبلات": "sphinx_reredirects.REDIRECT_FILE_DEFAULT_TEMPLATE",
}

IMPORT_MODULES = ['sphinx_reredirects']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_reredirects)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_REREDIRECTS_HELP = [
    "# sphinx_reredirects - مكتبة sphinx_reredirects للغة APL",
]

_SPHINX_REREDIRECTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_reredirects_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_REREDIRECTS_CONSTS:
        return SPHINX_REREDIRECTS_CONSTS[word]
    if word in SPHINX_REREDIRECTS_FUNCS:
        return SPHINX_REREDIRECTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_REREDIRECTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_REREDIRECTS_TOKEN.sub(_sphinx_reredirects_replace, text)
