Last updated: 2026-12-07

# مكتبة pysciqlop_cache للغة APL

مكتبة pysciqlop_cache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pysciqlop_cache`.

## التثبيت

```
عمار مكتبة تحميل pysciqlop_cache
```

أو من داخل مشروعك:

```apl
استورد pysciqlop_cache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pysciqlop_cache`، فلازم تكون متسطبة:

```
pip install pysciqlop-cache
```

## الكلمات اللي بتضيفها

**115 عنصراً عربياً** (الدوال: 112، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `pysciqlop_cache.Cache` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف` | `pysciqlop_cache.Cache.add` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف` | `pysciqlop_cache.Cache.delete` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_احذف_كثير` | `pysciqlop_cache.Cache.delete_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_اسحب` | `pysciqlop_cache.Cache.pop` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_امسح` | `pysciqlop_cache.Cache.clear` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_انتهاء` | `pysciqlop_cache.Cache.expire` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_تاوتش` | `pysciqlop_cache.Cache.touch` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ترانساكت` | `pysciqlop_cache.Cache.transact` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_تشيك` | `pysciqlop_cache.Cache.check` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب` | `pysciqlop_cache.Cache.get` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_كثير` | `pysciqlop_cache.Cache.get_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ديكر` | `pysciqlop_cache.Cache.decr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط` | `pysciqlop_cache.Cache.set` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_كثير` | `pysciqlop_cache.Cache.set_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_قفل` | `pysciqlop_cache.Cache.lock` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفاتيح` | `pysciqlop_cache.Cache.keys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ميمويز` | `pysciqlop_cache.Cache.memoize` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يتيركيس` | `pysciqlop_cache.Cache.iterkeys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يفيكت` | `pysciqlop_cache.Cache.evict` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_يكسيستس` | `pysciqlop_cache.Cache.exists` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ينكر` | `pysciqlop_cache.Cache.incr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير` | `pysciqlop_cache.serializers.PickleOOBSerializer` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_دومبس` | `pysciqlop_cache.serializers.PickleOOBSerializer.dumps` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_دومبس_تشونكس` | `pysciqlop_cache.serializers.PickleOOBSerializer.dumps_chunks` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_لودس` | `pysciqlop_cache.serializers.PickleOOBSerializer.loads` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير` | `pysciqlop_cache.serializers.PickleSerializer` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير_دومبس` | `pysciqlop_cache.serializers.PickleSerializer.dumps` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير_لودس` | `pysciqlop_cache.serializers.PickleSerializer.loads` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_جلب_سيرياليزير_حسب_اسم` | `pysciqlop_cache.serializers.get_serializer_by_name` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_سيرياليزير` | `pysciqlop_cache.serializers.Serializer` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_سيرياليزير_دومبس` | `pysciqlop_cache.serializers.Serializer.dumps` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_سيرياليزير_لودس` | `pysciqlop_cache.serializers.Serializer.loads` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير` | `pysciqlop_cache.serializers.MsgspecSerializer` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير_دومبس` | `pysciqlop_cache.serializers.MsgspecSerializer.dumps` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير_ريجيستير` | `pysciqlop_cache.serializers.MsgspecSerializer.register` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_مسجسبيك_سيرياليزير_لودس` | `pysciqlop_cache.serializers.MsgspecSerializer.loads` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة` | `pysciqlop_cache.FanoutCache` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_أضف` | `pysciqlop_cache.FanoutCache.add` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_احذف` | `pysciqlop_cache.FanoutCache.delete` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_احذف_كثير` | `pysciqlop_cache.FanoutCache.delete_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_اسحب` | `pysciqlop_cache.FanoutCache.pop` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_امسح` | `pysciqlop_cache.FanoutCache.clear` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_انتهاء` | `pysciqlop_cache.FanoutCache.expire` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_تاوتش` | `pysciqlop_cache.FanoutCache.touch` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ترانساكت` | `pysciqlop_cache.FanoutCache.transact` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_تشيك` | `pysciqlop_cache.FanoutCache.check` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_جلب` | `pysciqlop_cache.FanoutCache.get` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_جلب_كثير` | `pysciqlop_cache.FanoutCache.get_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ديكر` | `pysciqlop_cache.FanoutCache.decr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ضبط` | `pysciqlop_cache.FanoutCache.set` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ضبط_كثير` | `pysciqlop_cache.FanoutCache.set_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_قفل` | `pysciqlop_cache.FanoutCache.lock` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_مفاتيح` | `pysciqlop_cache.FanoutCache.keys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ميمويز` | `pysciqlop_cache.FanoutCache.memoize` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_يتيركيس` | `pysciqlop_cache.FanoutCache.iterkeys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_يفيكت` | `pysciqlop_cache.FanoutCache.evict` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_يكسيستس` | `pysciqlop_cache.FanoutCache.exists` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_ذاكرة_مؤقتة_ينكر` | `pysciqlop_cache.FanoutCache.incr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس` | `pysciqlop_cache.FanoutIndex` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_أضف` | `pysciqlop_cache.FanoutIndex.add` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_احذف` | `pysciqlop_cache.FanoutIndex.delete` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_احذف_كثير` | `pysciqlop_cache.FanoutIndex.delete_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_اسحب` | `pysciqlop_cache.FanoutIndex.pop` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_اسحب_عنصراً` | `pysciqlop_cache.FanoutIndex.popitem` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_امسح` | `pysciqlop_cache.FanoutIndex.clear` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_بيكيتيم` | `pysciqlop_cache.FanoutIndex.peekitem` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ترانساكت` | `pysciqlop_cache.FanoutIndex.transact` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_تشيك` | `pysciqlop_cache.FanoutIndex.check` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_جلب` | `pysciqlop_cache.FanoutIndex.get` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_جلب_كثير` | `pysciqlop_cache.FanoutIndex.get_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_حدّث` | `pysciqlop_cache.FanoutIndex.update` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ديكر` | `pysciqlop_cache.FanoutIndex.decr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ضبط` | `pysciqlop_cache.FanoutIndex.set` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ضبط_افتراضي` | `pysciqlop_cache.FanoutIndex.setdefault` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ضبط_كثير` | `pysciqlop_cache.FanoutIndex.set_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_عناصر` | `pysciqlop_cache.FanoutIndex.items` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_قيم` | `pysciqlop_cache.FanoutIndex.values` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_مفاتيح` | `pysciqlop_cache.FanoutIndex.keys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_يتيركيس` | `pysciqlop_cache.FanoutIndex.iterkeys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_يكسيستس` | `pysciqlop_cache.FanoutIndex.exists` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فاناوت_فهرس_ينكر` | `pysciqlop_cache.FanoutIndex.incr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس` | `pysciqlop_cache.Index` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_أضف` | `pysciqlop_cache.Index.add` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_احذف` | `pysciqlop_cache.Index.delete` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_احذف_كثير` | `pysciqlop_cache.Index.delete_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_اسحب` | `pysciqlop_cache.Index.pop` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_اسحب_عنصراً` | `pysciqlop_cache.Index.popitem` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_امسح` | `pysciqlop_cache.Index.clear` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_بيكيتيم` | `pysciqlop_cache.Index.peekitem` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_ترانساكت` | `pysciqlop_cache.Index.transact` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_تشيك` | `pysciqlop_cache.Index.check` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_جلب` | `pysciqlop_cache.Index.get` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_جلب_كثير` | `pysciqlop_cache.Index.get_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_حدّث` | `pysciqlop_cache.Index.update` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_ديكر` | `pysciqlop_cache.Index.decr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_ضبط` | `pysciqlop_cache.Index.set` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_ضبط_افتراضي` | `pysciqlop_cache.Index.setdefault` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_ضبط_كثير` | `pysciqlop_cache.Index.set_many` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_عناصر` | `pysciqlop_cache.Index.items` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_قيم` | `pysciqlop_cache.Index.values` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_مفاتيح` | `pysciqlop_cache.Index.keys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_يتيركيس` | `pysciqlop_cache.Index.iterkeys` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_يكسيستس` | `pysciqlop_cache.Index.exists` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_فهرس_ينكر` | `pysciqlop_cache.Index.incr` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_قفل` | `pysciqlop_cache.Lock` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_قفل_اكوير` | `pysciqlop_cache.Lock.acquire` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_قفل_ريليس` | `pysciqlop_cache.Lock.release` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_قفل_لوكيد` | `pysciqlop_cache.Lock.locked` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ميجرات_ميجرات` | `pysciqlop_cache.migrate.migrate` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ميجرات_مين` | `pysciqlop_cache.migrate.main` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_ميجرات_ينسوفيسينت_ديسك_سباك_خطأ` | `pysciqlop_cache.migrate.InsufficientDiskSpaceError` | دالة |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_MAGIC` | `pysciqlop_cache.serializers.PickleOOBSerializer.MAGIC` | ثابت |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_MIN_OOB_بوفير` | `pysciqlop_cache.serializers.PickleOOBSerializer.MIN_OOB_BUFFER` | ثابت |
| `بيسيقلوب_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_OOB_سيرياليزير_MIN_كومبريس_بوفير` | `pysciqlop_cache.serializers.PickleOOBSerializer.MIN_COMPRESS_BUFFER` | ثابت |
