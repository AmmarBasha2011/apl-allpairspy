"""مولّد تلقائياً — مكتبة allpairspy لـ APL.

مكتبة allpairspy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية allpairspy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALLPAIRSPY_FUNCS = {
    "البيرسبي_أزواج_ستوراج_أزواج_ستوراج": "allpairspy.pairs_storage.PairsStorage",
    "البيرسبي_أزواج_ستوراج_أزواج_ستوراج_أضف_تسلسل": "allpairspy.pairs_storage.PairsStorage.add_sequence",
    "البيرسبي_أزواج_ستوراج_أزواج_ستوراج_جلب_كومبس": "allpairspy.pairs_storage.PairsStorage.get_combs",
    "البيرسبي_أزواج_ستوراج_أزواج_ستوراج_جلب_نود_معلومات": "allpairspy.pairs_storage.PairsStorage.get_node_info",
    "البيرسبي_أزواج_ستوراج_مفتاح": "allpairspy.pairs_storage.key",
    "البيرسبي_أزواج_ستوراج_نود": "allpairspy.pairs_storage.Node",
    "البيرسبي_أزواج_ستوراج_نود_ينك_كاونتير": "allpairspy.pairs_storage.Node.inc_counter",
    "البيرسبي_البيرس_جلب_أقصى_كومبيناتيون_رقم": "allpairspy.allpairs.get_max_combination_number",
    "البيرسبي_البيرس_عنصر": "allpairspy.allpairs.Item",
    "البيرسبي_البيرس_عنصر_ضبط_ويغتس": "allpairspy.allpairs.Item.set_weights",
    "البيرسبي_البيرس_كل_أزواج": "allpairspy.allpairs.AllPairs",
    "البيرسبي_البيرس_كل_أزواج_التالي": "allpairspy.allpairs.AllPairs.next",
    "البيرسبي_البيرس_كمب_عنصر": "allpairspy.allpairs.cmp_item",
}

ALLPAIRSPY_CONSTS = {
}

IMPORT_MODULES = ['allpairspy', 'allpairspy.allpairs', 'allpairspy.pairs_storage']
IMPORT_CHECK = r"(?<![\w.])(?:allpairspy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALLPAIRSPY_HELP = [
    "# allpairspy - مكتبة allpairspy للغة APL",
]

_ALLPAIRSPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _allpairspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALLPAIRSPY_CONSTS:
        return ALLPAIRSPY_CONSTS[word]
    if word in ALLPAIRSPY_FUNCS:
        return ALLPAIRSPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALLPAIRSPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALLPAIRSPY_TOKEN.sub(_allpairspy_replace, text)
