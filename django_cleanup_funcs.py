"""مولّد تلقائياً — مكتبة django_cleanup لـ APL.

مكتبة django_cleanup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_cleanup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CLEANUP_FUNCS = {
    "دجانجو_كلينوب_ابس_كلينوب_إعداد": "django_cleanup.apps.CleanupConfig",
    "دجانجو_كلينوب_ابس_كلينوب_إعداد_ريدي": "django_cleanup.apps.CleanupConfig.ready",
    "دجانجو_كلينوب_ابس_كلينوب_سيليكتيد_إعداد": "django_cleanup.apps.CleanupSelectedConfig",
    "دجانجو_كلينوب_ابس_كلينوب_سيليكتيد_إعداد_ريدي": "django_cleanup.apps.CleanupSelectedConfig.ready",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_أضف_فيلد_فور_موديل": "django_cleanup.cache.add_field_for_model",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_احذف_ينستانك_ذاكرة_مؤقتة": "django_cleanup.cache.remove_instance_cache",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_بريبار": "django_cleanup.cache.prepare",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_دوتيد_مسار": "django_cleanup.cache.get_dotted_path",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلد": "django_cleanup.cache.get_field",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلد_اتر": "django_cleanup.cache.get_field_attr",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلد_ستوراج": "django_cleanup.cache.get_field_storage",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلدس_فور_موديل": "django_cleanup.cache.get_fields_for_model",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_مانجليد_سيليكت": "django_cleanup.cache.get_mangled_select",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_مانجليد_يجنور": "django_cleanup.cache.get_mangled_ignore",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_موديل_اسم": "django_cleanup.cache.get_model_name",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_فيلدس_افتراضي": "django_cleanup.cache.fields_default",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_فيلدس_فور_موديل_ينستانك": "django_cleanup.cache.fields_for_model_instance",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_فيلدس_قاموس_افتراضي": "django_cleanup.cache.fields_dict_default",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_كلينوب_فيلدس": "django_cleanup.cache.cleanup_fields",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_كلينوب_موديلس": "django_cleanup.cache.cleanup_models",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_ماك_كلينوب_ذاكرة_مؤقتة": "django_cleanup.cache.make_cleanup_cache",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_موديل_يملك_فيليفيلدس": "django_cleanup.cache.model_has_filefields",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_يجنور_موديل": "django_cleanup.cache.ignore_model",
    "دجانجو_كلينوب_ذاكرة_مؤقتة_يملك_ذاكرة_مؤقتة": "django_cleanup.cache.has_cache",
    "دجانجو_كلينوب_كلينوب_ريفريش": "django_cleanup.cleanup.refresh",
    "دجانجو_كلينوب_كلينوب_سيليكت": "django_cleanup.cleanup.select",
    "دجانجو_كلينوب_كلينوب_يجنور": "django_cleanup.cleanup.ignore",
    "دجانجو_كلينوب_هاندليرس_احذف_كل_بوست_احذف": "django_cleanup.handlers.delete_all_post_delete",
    "دجانجو_كلينوب_هاندليرس_احذف_ملف": "django_cleanup.handlers.delete_file",
    "دجانجو_كلينوب_هاندليرس_احذف_ولد_بوست_ساف": "django_cleanup.handlers.delete_old_post_save",
    "دجانجو_كلينوب_هاندليرس_ذاكرة_مؤقتة_وريجينال_بوست_ينيت": "django_cleanup.handlers.cache_original_post_init",
    "دجانجو_كلينوب_هاندليرس_فاك_ينستانك": "django_cleanup.handlers.FakeInstance",
    "دجانجو_كلينوب_هاندليرس_فالباك_بر_ساف": "django_cleanup.handlers.fallback_pre_save",
    "دجانجو_كلينوب_هاندليرس_كونيكت": "django_cleanup.handlers.connect",
}

DJANGO_CLEANUP_CONSTS = {
    "دجانجو_كلينوب_ذاكرة_مؤقتة_CACHE_NAME": "django_cleanup.cache.CACHE_NAME",
}

IMPORT_MODULES = ['django_cleanup', 'django_cleanup.apps', 'django_cleanup.cache', 'django_cleanup.cleanup', 'django_cleanup.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:django_cleanup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CLEANUP_HELP = [
    "# django_cleanup - مكتبة django_cleanup للغة APL",
]

_DJANGO_CLEANUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_cleanup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CLEANUP_CONSTS:
        return DJANGO_CLEANUP_CONSTS[word]
    if word in DJANGO_CLEANUP_FUNCS:
        return DJANGO_CLEANUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CLEANUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CLEANUP_TOKEN.sub(_django_cleanup_replace, text)
