"""مولّد تلقائياً — مكتبة loadimg لـ APL.

مكتبة loadimg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loadimg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOADIMG_FUNCS = {
    "لوديمج_لوديمج_مين": "loadimg.loadimg.main",
    "لوديمج_وتيلس_حمّل": "loadimg.utils.load",
    "لوديمج_وتيلس_حمّل_يمج": "loadimg.utils.load_img",
    "لوديمج_وتيلس_حمّل_يمجس": "loadimg.utils.load_imgs",
    "لوديمج_وتيلس_دونلود_يماج": "loadimg.utils.download_image",
    "لوديمج_وتيلس_ستارتس_ويث": "loadimg.utils.starts_with",
    "لوديمج_وتيلس_فاليدات_يماج": "loadimg.utils.validate_image",
    "لوديمج_وتيلس_هل_أساس_64": "loadimg.utils.isBase64",
    "لوديمج_وتيلس_يماج_إلى_اسي": "loadimg.utils.image_to_ascii",
    "لوديمج_وتيلس_يماج_إلى_انسي": "loadimg.utils.image_to_ansi",
}

LOADIMG_CONSTS = {
}

IMPORT_MODULES = ['loadimg', 'loadimg.loadimg', 'loadimg.utils']
IMPORT_CHECK = r"(?<![\w.])(?:loadimg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOADIMG_HELP = [
    "# loadimg - مكتبة loadimg للغة APL",
]

_LOADIMG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loadimg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOADIMG_CONSTS:
        return LOADIMG_CONSTS[word]
    if word in LOADIMG_FUNCS:
        return LOADIMG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOADIMG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOADIMG_TOKEN.sub(_loadimg_replace, text)
