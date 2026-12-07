"""مولّد تلقائياً — مكتبة vrplib لـ APL.

مكتبة vrplib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vrplib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VRPLIB_FUNCS = {
    "فربليب_بارس_بارس_ديستانسيس_بارس_ديستانسيس": "vrplib.parse.parse_distances.parse_distances",
    "فربليب_بارس_بارس_ديستانسيس_بيرويس_يوكليدين": "vrplib.parse.parse_distances.pairwise_euclidean",
    "فربليب_بارس_بارس_ديستانسيس_فروم_لوير_رو": "vrplib.parse.parse_distances.from_lower_row",
    "فربليب_بارس_بارس_وتيلس_نص_2_أسطر": "vrplib.parse.parse_utils.text2lines",
    "فربليب_بارس_بارس_وتيلس_ينفير_نوع": "vrplib.parse.parse_utils.infer_type",
}

VRPLIB_CONSTS = {
}

IMPORT_MODULES = ['vrplib', 'vrplib.parse.parse_distances', 'vrplib.parse.parse_solomon', 'vrplib.parse.parse_solution', 'vrplib.parse.parse_utils', 'vrplib.parse.parse_vrplib', 'vrplib.read.read_instance', 'vrplib.read.read_solution', 'vrplib.write.write_instance', 'vrplib.write.write_solution']
IMPORT_CHECK = r"(?<![\w.])(?:vrplib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VRPLIB_HELP = [
    "# vrplib - مكتبة vrplib للغة APL",
]

_VRPLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vrplib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VRPLIB_CONSTS:
        return VRPLIB_CONSTS[word]
    if word in VRPLIB_FUNCS:
        return VRPLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VRPLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VRPLIB_TOKEN.sub(_vrplib_replace, text)
