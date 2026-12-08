"""مولّد تلقائياً — مكتبة cropwiseworker لـ APL.

مكتبة cropwiseworker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cropwiseworker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CROPWISEWORKER_FUNCS = {
    "كروبويسيوركير_كروبويسيوركير_إلى_اوث": "cropwiseworker.cropwiseworker.to_auth",
    "كروبويسيوركير_كروبويسيوركير_إنشاء_ورتشارد_روس": "cropwiseworker.cropwiseworker.create_orchard_rows",
    "كروبويسيوركير_كروبويسيوركير_اجريماتريكس_داتاسيت": "cropwiseworker.cropwiseworker.agrimatrix_dataset",
    "كروبويسيوركير_كروبويسيوركير_بيانات_دونلودير": "cropwiseworker.cropwiseworker.data_downloader",
    "كروبويسيوركير_كروبويسيوركير_فيتش_تشانجيس": "cropwiseworker.cropwiseworker.fetch_changes",
}

CROPWISEWORKER_CONSTS = {
}

IMPORT_MODULES = ['cropwiseworker', 'cropwiseworker.cropwiseworker']
IMPORT_CHECK = r"(?<![\w.])(?:cropwiseworker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CROPWISEWORKER_HELP = [
    "# cropwiseworker - مكتبة cropwiseworker للغة APL",
]

_CROPWISEWORKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cropwiseworker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CROPWISEWORKER_CONSTS:
        return CROPWISEWORKER_CONSTS[word]
    if word in CROPWISEWORKER_FUNCS:
        return CROPWISEWORKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CROPWISEWORKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CROPWISEWORKER_TOKEN.sub(_cropwiseworker_replace, text)
