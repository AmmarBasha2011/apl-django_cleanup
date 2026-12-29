Last updated: 2026-12-04

# مكتبة django_cleanup للغة APL

مكتبة django_cleanup للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_cleanup`.

## التثبيت

```
عمار مكتبة تحميل django_cleanup
```

أو من داخل مشروعك:

```apl
استورد django_cleanup
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_cleanup`، فلازم تكون متسطبة:

```
pip install django-cleanup
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 34، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_كلينوب_ابس_كلينوب_إعداد` | `django_cleanup.apps.CleanupConfig` | دالة |
| `دجانجو_كلينوب_ابس_كلينوب_إعداد_ريدي` | `django_cleanup.apps.CleanupConfig.ready` | دالة |
| `دجانجو_كلينوب_ابس_كلينوب_سيليكتيد_إعداد` | `django_cleanup.apps.CleanupSelectedConfig` | دالة |
| `دجانجو_كلينوب_ابس_كلينوب_سيليكتيد_إعداد_ريدي` | `django_cleanup.apps.CleanupSelectedConfig.ready` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_أضف_فيلد_فور_موديل` | `django_cleanup.cache.add_field_for_model` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_احذف_ينستانك_ذاكرة_مؤقتة` | `django_cleanup.cache.remove_instance_cache` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_بريبار` | `django_cleanup.cache.prepare` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_دوتيد_مسار` | `django_cleanup.cache.get_dotted_path` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلد` | `django_cleanup.cache.get_field` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلد_اتر` | `django_cleanup.cache.get_field_attr` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلد_ستوراج` | `django_cleanup.cache.get_field_storage` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_فيلدس_فور_موديل` | `django_cleanup.cache.get_fields_for_model` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_مانجليد_سيليكت` | `django_cleanup.cache.get_mangled_select` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_مانجليد_يجنور` | `django_cleanup.cache.get_mangled_ignore` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_جلب_موديل_اسم` | `django_cleanup.cache.get_model_name` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_فيلدس_افتراضي` | `django_cleanup.cache.fields_default` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_فيلدس_فور_موديل_ينستانك` | `django_cleanup.cache.fields_for_model_instance` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_فيلدس_قاموس_افتراضي` | `django_cleanup.cache.fields_dict_default` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_كلينوب_فيلدس` | `django_cleanup.cache.cleanup_fields` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_كلينوب_موديلس` | `django_cleanup.cache.cleanup_models` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_ماك_كلينوب_ذاكرة_مؤقتة` | `django_cleanup.cache.make_cleanup_cache` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_موديل_يملك_فيليفيلدس` | `django_cleanup.cache.model_has_filefields` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_يجنور_موديل` | `django_cleanup.cache.ignore_model` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_يملك_ذاكرة_مؤقتة` | `django_cleanup.cache.has_cache` | دالة |
| `دجانجو_كلينوب_كلينوب_ريفريش` | `django_cleanup.cleanup.refresh` | دالة |
| `دجانجو_كلينوب_كلينوب_سيليكت` | `django_cleanup.cleanup.select` | دالة |
| `دجانجو_كلينوب_كلينوب_يجنور` | `django_cleanup.cleanup.ignore` | دالة |
| `دجانجو_كلينوب_هاندليرس_احذف_كل_بوست_احذف` | `django_cleanup.handlers.delete_all_post_delete` | دالة |
| `دجانجو_كلينوب_هاندليرس_احذف_ملف` | `django_cleanup.handlers.delete_file` | دالة |
| `دجانجو_كلينوب_هاندليرس_احذف_ولد_بوست_ساف` | `django_cleanup.handlers.delete_old_post_save` | دالة |
| `دجانجو_كلينوب_هاندليرس_ذاكرة_مؤقتة_وريجينال_بوست_ينيت` | `django_cleanup.handlers.cache_original_post_init` | دالة |
| `دجانجو_كلينوب_هاندليرس_فاك_ينستانك` | `django_cleanup.handlers.FakeInstance` | دالة |
| `دجانجو_كلينوب_هاندليرس_فالباك_بر_ساف` | `django_cleanup.handlers.fallback_pre_save` | دالة |
| `دجانجو_كلينوب_هاندليرس_كونيكت` | `django_cleanup.handlers.connect` | دالة |
| `دجانجو_كلينوب_ذاكرة_مؤقتة_CACHE_NAME` | `django_cleanup.cache.CACHE_NAME` | ثابت |
