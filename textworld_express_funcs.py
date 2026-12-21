"""مولّد تلقائياً — مكتبة textworld_express لـ APL.

مكتبة textworld_express للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textworld_express، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTWORLD_EXPRESS_FUNCS = {
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف": "textworld_express.textworld_express.TextWorldExpressEnv",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_أضف_ستيب_إلى_هيستوري": "textworld_express.textworld_express.TextWorldExpressEnv.addStepToHistory",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_أغلق": "textworld_express.textworld_express.TextWorldExpressEnv.close",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_امسح_شغّل_هيستوري": "textworld_express.textworld_express.TextWorldExpressEnv.clearRunHistory",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_بارس_JSON_ريسبونس": "textworld_express.textworld_express.TextWorldExpressEnv.parseJSONResponse",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_تاسك_ديسكريبتيون": "textworld_express.textworld_express.TextWorldExpressEnv.getTaskDescription",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_جام_ناميس": "textworld_express.textworld_express.TextWorldExpressEnv.getGameNames",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_جولد_اكتيون_تسلسل": "textworld_express.textworld_express.TextWorldExpressEnv.getGoldActionSequence",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_جينيراتيون_بروبيرتيس": "textworld_express.textworld_express.TextWorldExpressEnv.getGenerationProperties",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_شغّل_هيستوري": "textworld_express.textworld_express.TextWorldExpressEnv.getRunHistory",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_عشوائي_سيد_ترين": "textworld_express.textworld_express.TextWorldExpressEnv.getRandomSeedTrain",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_عشوائي_سيد_تيست": "textworld_express.textworld_express.TextWorldExpressEnv.getRandomSeedTest",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_عشوائي_سيد_ديف": "textworld_express.textworld_express.TextWorldExpressEnv.getRandomSeedDev",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_فاليد_سيدس_ترين": "textworld_express.textworld_express.TextWorldExpressEnv.getValidSeedsTrain",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_فاليد_سيدس_تيست": "textworld_express.textworld_express.TextWorldExpressEnv.getValidSeedsTest",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_فاليد_سيدس_ديف": "textworld_express.textworld_express.TextWorldExpressEnv.getValidSeedsDev",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_نوم_ستيبس": "textworld_express.textworld_express.TextWorldExpressEnv.getNumSteps",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_جلب_وبجيكت_تري": "textworld_express.textworld_express.TextWorldExpressEnv.getObjectTree",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_حمّل": "textworld_express.textworld_express.TextWorldExpressEnv.load",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_ديسيرياليز": "textworld_express.textworld_express.TextWorldExpressEnv.deserialize",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_ريسيت": "textworld_express.textworld_express.TextWorldExpressEnv.reset",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_ستيب": "textworld_express.textworld_express.TextWorldExpressEnv.step",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_سيرياليز": "textworld_express.textworld_express.TextWorldExpressEnv.serialize",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_نص_ورلد_يكسبريس_ينف_كلون": "textworld_express.textworld_express.TextWorldExpressEnv.clone",
    "باي_موجة_ثالثة_كونستانتس_هل_ين_ديبوج_نمط": "textworld_express.constants.is_in_debug_mode",
}

TEXTWORLD_EXPRESS_CONSTS = {
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_DEBUG_MODE": "textworld_express.textworld_express.DEBUG_MODE",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_JAR_PATH": "textworld_express.textworld_express.JAR_PATH",
    "باي_موجة_ثالثة_تيكستورلد_يكسبريس_باسيباث": "textworld_express.textworld_express.BASEPATH",
    "باي_موجة_ثالثة_كونستانتس_DEBUG_MODE": "textworld_express.constants.DEBUG_MODE",
    "باي_موجة_ثالثة_كونستانتس_JAR_FILE": "textworld_express.constants.JAR_FILE",
    "باي_موجة_ثالثة_كونستانتس_JAR_PATH": "textworld_express.constants.JAR_PATH",
    "باي_موجة_ثالثة_كونستانتس_باسيباث": "textworld_express.constants.BASEPATH",
}

IMPORT_MODULES = ['textworld_express', 'textworld_express.constants', 'textworld_express.textworld_express']
IMPORT_CHECK = r"(?<![\w.])(?:textworld_express)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTWORLD_EXPRESS_HELP = [
    "# textworld_express - مكتبة textworld_express للغة APL",
]

_TEXTWORLD_EXPRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textworld_express_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTWORLD_EXPRESS_CONSTS:
        return TEXTWORLD_EXPRESS_CONSTS[word]
    if word in TEXTWORLD_EXPRESS_FUNCS:
        return TEXTWORLD_EXPRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTWORLD_EXPRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTWORLD_EXPRESS_TOKEN.sub(_textworld_express_replace, text)
