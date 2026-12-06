"""مولّد تلقائياً — مكتبة django_pandas لـ APL.

مكتبة django_pandas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_pandas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_PANDAS_FUNCS = {
    "دجانجو_بانداس_ماناجيرس_إنشاء_باس_ثراوغ_ماناجير_فور_كويريسيت_كلاس": "django_pandas.managers.create_pass_through_manager_for_queryset_class",
    "دجانجو_بانداس_ماناجيرس_باس_ثراوغ_ماناجير": "django_pandas.managers.PassThroughManager",
    "دجانجو_بانداس_ماناجيرس_باس_ثراوغ_ماناجير_ميكسين": "django_pandas.managers.PassThroughManagerMixin",
    "دجانجو_بانداس_ماناجيرس_باس_ثراوغ_ماناجير_ميكسين_جلب_كويري_ضبط": "django_pandas.managers.PassThroughManagerMixin.get_query_set",
    "دجانجو_بانداس_ماناجيرس_باس_ثراوغ_ماناجير_ميكسين_جلب_كويريسيت": "django_pandas.managers.PassThroughManagerMixin.get_queryset",
    "دجانجو_بانداس_ماناجيرس_باس_ثراوغ_ماناجير_ميكسين_فور_كويريسيت_كلاس": "django_pandas.managers.PassThroughManagerMixin.for_queryset_class",
    "دجانجو_بانداس_ماناجيرس_بيانات_فرام_كويري_ضبط": "django_pandas.managers.DataFrameQuerySet",
    "دجانجو_بانداس_ماناجيرس_بيانات_فرام_كويري_ضبط_إلى_بيفوت_تابل": "django_pandas.managers.DataFrameQuerySet.to_pivot_table",
    "دجانجو_بانداس_ماناجيرس_بيانات_فرام_كويري_ضبط_إلى_تيميسيريس": "django_pandas.managers.DataFrameQuerySet.to_timeseries",
    "دجانجو_بانداس_ماناجيرس_بيانات_فرام_كويري_ضبط_إلى_داتافرام": "django_pandas.managers.DataFrameQuerySet.to_dataframe",
    "دجانجو_بانداس_وتيلس_بويلد_حدّث_فونكتيونس": "django_pandas.utils.build_update_functions",
    "دجانجو_بانداس_وتيلس_جلب_أساس_ذاكرة_مؤقتة_مفتاح": "django_pandas.utils.get_base_cache_key",
    "دجانجو_بانداس_وتيلس_جلب_ذاكرة_مؤقتة_مفتاح": "django_pandas.utils.get_cache_key",
    "دجانجو_بانداس_وتيلس_جلب_ريلاتيد_موديل": "django_pandas.utils.get_related_model",
    "دجانجو_بانداس_وتيلس_جلب_موديل_اسم": "django_pandas.utils.get_model_name",
    "دجانجو_بانداس_وتيلس_حدّث_ويث_فيربوس": "django_pandas.utils.update_with_verbose",
    "دجانجو_بانداس_وتيلس_ريبلاك_بك": "django_pandas.utils.replace_pk",
    "دجانجو_بانداس_وتيلس_ريبلاك_فروم_تشويسيس": "django_pandas.utils.replace_from_choices",
    "دجانجو_بانداس_وتيلس_ينفاليدات": "django_pandas.utils.invalidate",
    "دجانجو_بانداس_وتيلس_ينفاليدات_سيجنال_هاندلير": "django_pandas.utils.invalidate_signal_handler",
    "دجانجو_بانداس_يو_إلى_فيلدس": "django_pandas.io.to_fields",
    "دجانجو_بانداس_يو_اقرأ_فرام": "django_pandas.io.read_frame",
    "دجانجو_بانداس_يو_هل_قيم_كويريسيت": "django_pandas.io.is_values_queryset",
    "دجانجو_بانداس_يو_وبجيكت_إلى_قاموس": "django_pandas.io.object_to_dict",
}

DJANGO_PANDAS_CONSTS = {
}

IMPORT_MODULES = ['django_pandas', 'django_pandas.io', 'django_pandas.managers', 'django_pandas.utils']
IMPORT_CHECK = r"(?<![\w.])(?:django_pandas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_PANDAS_HELP = [
    "# django_pandas - مكتبة django_pandas للغة APL",
]

_DJANGO_PANDAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_pandas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_PANDAS_CONSTS:
        return DJANGO_PANDAS_CONSTS[word]
    if word in DJANGO_PANDAS_FUNCS:
        return DJANGO_PANDAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_PANDAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_PANDAS_TOKEN.sub(_django_pandas_replace, text)
