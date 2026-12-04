"""مولّد تلقائياً — مكتبة fancycompleter لـ APL.

مكتبة fancycompleter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fancycompleter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FANCYCOMPLETER_FUNCS = {
    "فانسيكومبليتير_افتراضي_إعداد": "fancycompleter.DefaultConfig",
    "فانسيكومبليتير_افتراضي_إعداد_جد_بيريبل": "fancycompleter.DefaultConfig.find_pyrepl",
    "فانسيكومبليتير_افتراضي_إعداد_جد_بيريدلين": "fancycompleter.DefaultConfig.find_pyreadline",
    "فانسيكومبليتير_افتراضي_إعداد_جد_بيست_ريدلين": "fancycompleter.DefaultConfig.find_best_readline",
    "فانسيكومبليتير_افتراضي_إعداد_سيتوب": "fancycompleter.DefaultConfig.setup",
    "فانسيكومبليتير_سيتوب": "fancycompleter.setup",
    "فانسيكومبليتير_سيتوب_هيستوري": "fancycompleter.setup_history",
    "فانسيكومبليتير_كولور": "fancycompleter.Color",
    "فانسيكومبليتير_كولور_ضبط": "fancycompleter.Color.set",
    "فانسيكومبليتير_كومبليتير": "fancycompleter.Completer",
    "فانسيكومبليتير_كومبليتير_اتر_مطابقات": "fancycompleter.Completer.attr_matches",
    "فانسيكومبليتير_كومبليتير_جلوبال_مطابقات": "fancycompleter.Completer.global_matches",
    "فانسيكومبليتير_كومبليتير_كولور_فور_وبج": "fancycompleter.Completer.color_for_obj",
    "فانسيكومبليتير_كومبليتير_كولور_مطابقات": "fancycompleter.Completer.color_matches",
    "فانسيكومبليتير_كومبليتير_كومبليت": "fancycompleter.Completer.complete",
    "فانسيكومبليتير_كومونبريفيكس": "fancycompleter.commonprefix",
    "فانسيكومبليتير_كونفيجورابل_كلاس": "fancycompleter.ConfigurableClass",
    "فانسيكومبليتير_كونفيجورابل_كلاس_جلب_إعداد": "fancycompleter.ConfigurableClass.get_config",
    "فانسيكومبليتير_يكسيكفيل": "fancycompleter.execfile",
    "فانسيكومبليتير_يملك_ليبيديت": "fancycompleter.has_libedit",
    "فانسيكومبليتير_ينتيراكت": "fancycompleter.interact",
    "فانسيكومبليتير_ينتيراكت_بيريبل": "fancycompleter.interact_pyrepl",
}

FANCYCOMPLETER_CONSTS = {
    "فانسيكومبليتير_فيرسيون_TYPE_تشيكينج": "fancycompleter.version.TYPE_CHECKING",
}

IMPORT_MODULES = ['fancycompleter', 'fancycompleter.version']
IMPORT_CHECK = r"(?<![\w.])(?:fancycompleter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FANCYCOMPLETER_HELP = [
    "# fancycompleter - مكتبة fancycompleter للغة APL",
]

_FANCYCOMPLETER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fancycompleter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FANCYCOMPLETER_CONSTS:
        return FANCYCOMPLETER_CONSTS[word]
    if word in FANCYCOMPLETER_FUNCS:
        return FANCYCOMPLETER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FANCYCOMPLETER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FANCYCOMPLETER_TOKEN.sub(_fancycompleter_replace, text)
