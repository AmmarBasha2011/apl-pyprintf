"""مولّد تلقائياً — مكتبة pyprintf لـ APL.

مكتبة pyprintf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyprintf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPRINTF_FUNCS = {
    "بيبرينتف_كور_إعداد": "pyprintf.core.config",
    "بيبرينتف_كور_بارس_تري_نود": "pyprintf.core.ParseTreeNode",
    "بيبرينتف_كور_بارس_نتيجة": "pyprintf.core.ParseResult",
    "بيبرينتف_كور_بي_برينتف_إعداد": "pyprintf.core.PyPrintfConfig",
    "بيبرينتف_كور_بي_برينتف_إعداد_الو_كومبوتيد_قيمة": "pyprintf.core.PyPrintfConfig.allow_computed_value",
    "بيبرينتف_كور_بي_برينتف_إعداد_بريسيرف_ونماتشيد_بلاسيهولدير": "pyprintf.core.PyPrintfConfig.preserve_unmatched_placeholder",
    "بيبرينتف_كور_بي_برينتف_إعداد_ثرو_خطأ_عند_ونماتشيد": "pyprintf.core.PyPrintfConfig.throw_error_on_unmatched",
    "بيبرينتف_كور_بي_برينتف_إعداد_جلب_إحصاءات": "pyprintf.core.PyPrintfConfig.get_stats",
    "بيبرينتف_كور_بي_برينتف_إعداد_سبرينتف": "pyprintf.core.PyPrintfConfig.sprintf",
    "بيبرينتف_كور_بي_برينتف_إعداد_فاليدات_اند_ميرج_خيارات": "pyprintf.core.PyPrintfConfig.validate_and_merge_options",
    "بيبرينتف_كور_بي_برينتف_إعداد_فسبرينتف": "pyprintf.core.PyPrintfConfig.vsprintf",
    "بيبرينتف_كور_سبرينتف": "pyprintf.core.Sprintf",
    "بيبرينتف_كور_سبرينتف_فسبرينتف": "pyprintf.core.Sprintf.vsprintf",
    "بيبرينتف_كور_سبرينتف_فورمات": "pyprintf.core.sprintf_format",
}

PYPRINTF_CONSTS = {
    "بيبرينتف_كور_MAX_INT32": "pyprintf.core.MAX_INT32",
    "بيبرينتف_كور_MAX_وينت32": "pyprintf.core.MAX_UINT32",
    "بيبرينتف_كور_MIN_INT32": "pyprintf.core.MIN_INT32",
}

IMPORT_MODULES = ['pyprintf', 'pyprintf.core']
IMPORT_CHECK = r"(?<![\w.])(?:pyprintf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPRINTF_HELP = [
    "# pyprintf - مكتبة pyprintf للغة APL",
]

_PYPRINTF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyprintf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPRINTF_CONSTS:
        return PYPRINTF_CONSTS[word]
    if word in PYPRINTF_FUNCS:
        return PYPRINTF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPRINTF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPRINTF_TOKEN.sub(_pyprintf_replace, text)
