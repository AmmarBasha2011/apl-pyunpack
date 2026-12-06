"""مولّد تلقائياً — مكتبة pyunpack لـ APL.

مكتبة pyunpack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyunpack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYUNPACK_FUNCS = {
    "بيونباك_ارتشيف": "pyunpack.Archive",
    "بيونباك_ارتشيف_يكستراكتال": "pyunpack.Archive.extractall",
    "بيونباك_ارتشيف_يكستراكتال_باتول": "pyunpack.Archive.extractall_patool",
    "بيونباك_ارتشيف_يكستراكتال_زيبفيل": "pyunpack.Archive.extractall_zipfile",
    "بيونباك_باتول_خطأ": "pyunpack.PatoolError",
    "بيونباك_كلي_يكستراكتال": "pyunpack.cli.extractall",
}

PYUNPACK_CONSTS = {
}

IMPORT_MODULES = ['pyunpack', 'pyunpack.cli']
IMPORT_CHECK = r"(?<![\w.])(?:pyunpack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYUNPACK_HELP = [
    "# pyunpack - مكتبة pyunpack للغة APL",
]

_PYUNPACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyunpack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYUNPACK_CONSTS:
        return PYUNPACK_CONSTS[word]
    if word in PYUNPACK_FUNCS:
        return PYUNPACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYUNPACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYUNPACK_TOKEN.sub(_pyunpack_replace, text)
