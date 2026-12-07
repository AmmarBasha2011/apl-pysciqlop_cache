"""مولّد تلقائياً — مكتبة pysciqlop_cache لـ APL.

مكتبة pysciqlop_cache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysciqlop_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSCIQLOP_CACHE_FUNCS = {
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "pysciqlop_cache.Cache",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف": "pysciqlop_cache.Cache.add",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف": "pysciqlop_cache.Cache.delete",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف_كثير": "pysciqlop_cache.Cache.delete_many",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_اسحب": "pysciqlop_cache.Cache.pop",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_امسح": "pysciqlop_cache.Cache.clear",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_انتهاء": "pysciqlop_cache.Cache.expire",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_تاوتش": "pysciqlop_cache.Cache.touch",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ترانساكت": "pysciqlop_cache.Cache.transact",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_تشيك": "pysciqlop_cache.Cache.check",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب": "pysciqlop_cache.Cache.get",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_كثير": "pysciqlop_cache.Cache.get_many",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ديكر": "pysciqlop_cache.Cache.decr",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط": "pysciqlop_cache.Cache.set",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_كثير": "pysciqlop_cache.Cache.set_many",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_قفل": "pysciqlop_cache.Cache.lock",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفاتيح": "pysciqlop_cache.Cache.keys",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ميمويز": "pysciqlop_cache.Cache.memoize",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يتيركيس": "pysciqlop_cache.Cache.iterkeys",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يفيكت": "pysciqlop_cache.Cache.evict",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يكسيستس": "pysciqlop_cache.Cache.exists",
    "بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ينكر": "pysciqlop_cache.Cache.incr",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير": "pysciqlop_cache.serializers.PickleOOBSerializer",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_دومبس": "pysciqlop_cache.serializers.PickleOOBSerializer.dumps",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_دومبس_تشونكس": "pysciqlop_cache.serializers.PickleOOBSerializer.dumps_chunks",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_لودس": "pysciqlop_cache.serializers.PickleOOBSerializer.loads",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير": "pysciqlop_cache.serializers.PickleSerializer",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير_دومبس": "pysciqlop_cache.serializers.PickleSerializer.dumps",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير_لودس": "pysciqlop_cache.serializers.PickleSerializer.loads",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_جلب_سيرياليزير_حسب_اسم": "pysciqlop_cache.serializers.get_serializer_by_name",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_سيرياليزير": "pysciqlop_cache.serializers.Serializer",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_سيرياليزير_دومبس": "pysciqlop_cache.serializers.Serializer.dumps",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_سيرياليزير_لودس": "pysciqlop_cache.serializers.Serializer.loads",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير": "pysciqlop_cache.serializers.MsgspecSerializer",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير_دومبس": "pysciqlop_cache.serializers.MsgspecSerializer.dumps",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير_ريجيستير": "pysciqlop_cache.serializers.MsgspecSerializer.register",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير_لودس": "pysciqlop_cache.serializers.MsgspecSerializer.loads",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة": "pysciqlop_cache.FanoutCache",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_أضف": "pysciqlop_cache.FanoutCache.add",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_احذف": "pysciqlop_cache.FanoutCache.delete",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_احذف_كثير": "pysciqlop_cache.FanoutCache.delete_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_اسحب": "pysciqlop_cache.FanoutCache.pop",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_امسح": "pysciqlop_cache.FanoutCache.clear",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_انتهاء": "pysciqlop_cache.FanoutCache.expire",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_تاوتش": "pysciqlop_cache.FanoutCache.touch",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ترانساكت": "pysciqlop_cache.FanoutCache.transact",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_تشيك": "pysciqlop_cache.FanoutCache.check",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_جلب": "pysciqlop_cache.FanoutCache.get",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_جلب_كثير": "pysciqlop_cache.FanoutCache.get_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ديكر": "pysciqlop_cache.FanoutCache.decr",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ضبط": "pysciqlop_cache.FanoutCache.set",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ضبط_كثير": "pysciqlop_cache.FanoutCache.set_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_قفل": "pysciqlop_cache.FanoutCache.lock",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_مفاتيح": "pysciqlop_cache.FanoutCache.keys",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ميمويز": "pysciqlop_cache.FanoutCache.memoize",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_يتيركيس": "pysciqlop_cache.FanoutCache.iterkeys",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_يفيكت": "pysciqlop_cache.FanoutCache.evict",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_يكسيستس": "pysciqlop_cache.FanoutCache.exists",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ينكر": "pysciqlop_cache.FanoutCache.incr",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس": "pysciqlop_cache.FanoutIndex",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_أضف": "pysciqlop_cache.FanoutIndex.add",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_احذف": "pysciqlop_cache.FanoutIndex.delete",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_احذف_كثير": "pysciqlop_cache.FanoutIndex.delete_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_اسحب": "pysciqlop_cache.FanoutIndex.pop",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_اسحب_عنصراً": "pysciqlop_cache.FanoutIndex.popitem",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_امسح": "pysciqlop_cache.FanoutIndex.clear",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_بيكيتيم": "pysciqlop_cache.FanoutIndex.peekitem",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ترانساكت": "pysciqlop_cache.FanoutIndex.transact",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_تشيك": "pysciqlop_cache.FanoutIndex.check",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_جلب": "pysciqlop_cache.FanoutIndex.get",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_جلب_كثير": "pysciqlop_cache.FanoutIndex.get_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_حدّث": "pysciqlop_cache.FanoutIndex.update",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ديكر": "pysciqlop_cache.FanoutIndex.decr",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ضبط": "pysciqlop_cache.FanoutIndex.set",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ضبط_افتراضي": "pysciqlop_cache.FanoutIndex.setdefault",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ضبط_كثير": "pysciqlop_cache.FanoutIndex.set_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_عناصر": "pysciqlop_cache.FanoutIndex.items",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_قيم": "pysciqlop_cache.FanoutIndex.values",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_مفاتيح": "pysciqlop_cache.FanoutIndex.keys",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_يتيركيس": "pysciqlop_cache.FanoutIndex.iterkeys",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_يكسيستس": "pysciqlop_cache.FanoutIndex.exists",
    "بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ينكر": "pysciqlop_cache.FanoutIndex.incr",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس": "pysciqlop_cache.Index",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_أضف": "pysciqlop_cache.Index.add",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_احذف": "pysciqlop_cache.Index.delete",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_احذف_كثير": "pysciqlop_cache.Index.delete_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_اسحب": "pysciqlop_cache.Index.pop",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_اسحب_عنصراً": "pysciqlop_cache.Index.popitem",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_امسح": "pysciqlop_cache.Index.clear",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_بيكيتيم": "pysciqlop_cache.Index.peekitem",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_ترانساكت": "pysciqlop_cache.Index.transact",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_تشيك": "pysciqlop_cache.Index.check",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_جلب": "pysciqlop_cache.Index.get",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_جلب_كثير": "pysciqlop_cache.Index.get_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_حدّث": "pysciqlop_cache.Index.update",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_ديكر": "pysciqlop_cache.Index.decr",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_ضبط": "pysciqlop_cache.Index.set",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_ضبط_افتراضي": "pysciqlop_cache.Index.setdefault",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_ضبط_كثير": "pysciqlop_cache.Index.set_many",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_عناصر": "pysciqlop_cache.Index.items",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_قيم": "pysciqlop_cache.Index.values",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_مفاتيح": "pysciqlop_cache.Index.keys",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_يتيركيس": "pysciqlop_cache.Index.iterkeys",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_يكسيستس": "pysciqlop_cache.Index.exists",
    "بيسيقلوب_ذاكرة_مؤقتة_فهرس_ينكر": "pysciqlop_cache.Index.incr",
    "بيسيقلوب_ذاكرة_مؤقتة_قفل": "pysciqlop_cache.Lock",
    "بيسيقلوب_ذاكرة_مؤقتة_قفل_اكوير": "pysciqlop_cache.Lock.acquire",
    "بيسيقلوب_ذاكرة_مؤقتة_قفل_ريليس": "pysciqlop_cache.Lock.release",
    "بيسيقلوب_ذاكرة_مؤقتة_قفل_لوكيد": "pysciqlop_cache.Lock.locked",
    "بيسيقلوب_ذاكرة_مؤقتة_ميجرات_ميجرات": "pysciqlop_cache.migrate.migrate",
    "بيسيقلوب_ذاكرة_مؤقتة_ميجرات_مين": "pysciqlop_cache.migrate.main",
    "بيسيقلوب_ذاكرة_مؤقتة_ميجرات_ينسوفيسينت_ديسك_سباك_خطأ": "pysciqlop_cache.migrate.InsufficientDiskSpaceError",
}

PYSCIQLOP_CACHE_CONSTS = {
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_MAGIC": "pysciqlop_cache.serializers.PickleOOBSerializer.MAGIC",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_MIN_OOB_بوفير": "pysciqlop_cache.serializers.PickleOOBSerializer.MIN_OOB_BUFFER",
    "بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_MIN_كومبريس_بوفير": "pysciqlop_cache.serializers.PickleOOBSerializer.MIN_COMPRESS_BUFFER",
}

IMPORT_MODULES = ['pysciqlop_cache', 'pysciqlop_cache.migrate', 'pysciqlop_cache.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:pysciqlop_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSCIQLOP_CACHE_HELP = [
    "# pysciqlop_cache - مكتبة pysciqlop_cache للغة APL",
]

_PYSCIQLOP_CACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysciqlop_cache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSCIQLOP_CACHE_CONSTS:
        return PYSCIQLOP_CACHE_CONSTS[word]
    if word in PYSCIQLOP_CACHE_FUNCS:
        return PYSCIQLOP_CACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSCIQLOP_CACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSCIQLOP_CACHE_TOKEN.sub(_pysciqlop_cache_replace, text)
