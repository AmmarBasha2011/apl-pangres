"""مولّد تلقائياً — مكتبة pangres لـ APL.

مكتبة pangres للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pangres، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANGRES_FUNCS = {
    "بانجريس_ترانساكتيون_ترانساكتيون_هاندلير": "pangres.transaction.TransactionHandler",
    "بانجريس_كور_اوبسيرت": "pangres.core.aupsert",
    "بانجريس_كور_وبسيرت": "pangres.core.upsert",
    "بانجريس_لوجير_سجل": "pangres.logger.log",
    "بانجريس_هيلبيرس_فاليدات_تشونكسيز_بارام": "pangres.helpers.validate_chunksize_param",
    "بانجريس_وبسيرت_كويري_وبسيرت_كويري": "pangres.upsert_query.UpsertQuery",
    "بانجريس_وبسيرت_كويري_وبسيرت_كويري_إنشاء_كويري": "pangres.upsert_query.UpsertQuery.create_query",
    "بانجريس_وبسيرت_كويري_وبسيرت_كويري_ايكسيكوت": "pangres.upsert_query.UpsertQuery.aexecute",
    "بانجريس_وبسيرت_كويري_وبسيرت_كويري_يكسيكوت": "pangres.upsert_query.UpsertQuery.execute",
    "بانجريس_وتيلس_ادجوست_تشونكسيز": "pangres.utils.adjust_chunksize",
    "بانجريس_وتيلس_فيكس_بسيكوبج_2_باد_كولس": "pangres.utils.fix_psycopg2_bad_cols",
    "بانجريس_يكسامبليس_دوكس_يكسامبل_تابل": "pangres.examples.DocsExampleTable",
    "بانجريس_يكسيبتيونس_باد_كولومن_ناميس_استثناء": "pangres.exceptions.BadColumnNamesException",
    "بانجريس_يكسيبتيونس_تو_كثير_كولومنس_فور_وبسيرت_استثناء": "pangres.exceptions.TooManyColumnsForUpsertException",
    "بانجريس_يكسيبتيونس_دوبليكات_قيم_ين_فهرس_استثناء": "pangres.exceptions.DuplicateValuesInIndexException",
    "بانجريس_يكسيبتيونس_دوبليكات_لابيلس_استثناء": "pangres.exceptions.DuplicateLabelsException",
    "بانجريس_يكسيبتيونس_ميسينج_فهرس_ليفيل_ين_سقل_استثناء": "pangres.exceptions.MissingIndexLevelInSqlException",
    "بانجريس_يكسيبتيونس_وناميد_فهرس_ليفيلس_استثناء": "pangres.exceptions.UnnamedIndexLevelsException",
    "بانجريس_يكسيبتيونس_يملك_نو_ستشيما_سيستيم_استثناء": "pangres.exceptions.HasNoSchemaSystemException",
    "بانجريس_يكسيكوتور_يكسيكوتور": "pangres.executor.Executor",
    "بانجريس_يكسيكوتور_يكسيكوتور_ايكسيكوت": "pangres.executor.Executor.aexecute",
    "بانجريس_يكسيكوتور_يكسيكوتور_ايكسيكوت_يلد": "pangres.executor.Executor.aexecute_yield",
    "بانجريس_يكسيكوتور_يكسيكوتور_يكسيكوت": "pangres.executor.Executor.execute",
    "بانجريس_يكسيكوتور_يكسيكوتور_يكسيكوت_يلد": "pangres.executor.Executor.execute_yield",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين": "pangres.engine.PandasSpecialEngine",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_أضف_جديد_كولومنس": "pangres.engine.PandasSpecialEngine.add_new_columns",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_إنشاء_تابل_يف_نوت_يكسيستس": "pangres.engine.PandasSpecialEngine.create_table_if_not_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_إنشاء_ستشيما_يف_نوت_يكسيستس": "pangres.engine.PandasSpecialEngine.create_schema_if_not_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اتابل_يكسيستس": "pangres.engine.PandasSpecialEngine.atable_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اجيت_يمبتي_كولومنس": "pangres.engine.PandasSpecialEngine.aget_empty_columns",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اد_جديد_كولومنس": "pangres.engine.PandasSpecialEngine.aadd_new_columns",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_ادابت_دتيب_من_يمبتي_دب_كولومنس": "pangres.engine.PandasSpecialEngine.aadapt_dtype_of_empty_db_columns",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_ادابت_دتيب_من_يمبتي_دب_كولومنس_2": "pangres.engine.PandasSpecialEngine.adapt_dtype_of_empty_db_columns",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_استشيما_يكسيستس": "pangres.engine.PandasSpecialEngine.aschema_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اكريت_تابل_يف_نوت_يكسيستس": "pangres.engine.PandasSpecialEngine.acreate_table_if_not_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اكريت_ستشيما_يف_نوت_يكسيستس": "pangres.engine.PandasSpecialEngine.acreate_schema_if_not_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اوبسيرت": "pangres.engine.PandasSpecialEngine.aupsert",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_اوبسيرت_يلد": "pangres.engine.PandasSpecialEngine.aupsert_yield",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_تابل_يكسيستس": "pangres.engine.PandasSpecialEngine.table_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_دب_تابل_ستشيما": "pangres.engine.PandasSpecialEngine.get_db_table_schema",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_دب_كولومنس_ناميس": "pangres.engine.PandasSpecialEngine.get_db_columns_names",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_يمبتي_كولومنس": "pangres.engine.PandasSpecialEngine.get_empty_columns",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_يمبتي_كولومنس_جت_سقلا_14": "pangres.engine.PandasSpecialEngine.get_empty_columns_gt_sqla_14",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_يمبتي_كولومنس_سقلا_13": "pangres.engine.PandasSpecialEngine.get_empty_columns_sqla_13",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_ستشيما_يكسيستس": "pangres.engine.PandasSpecialEngine.schema_exists",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_وبسيرت": "pangres.engine.PandasSpecialEngine.upsert",
    "بانجريس_ينجين_بانداس_سبيسيال_ينجين_وبسيرت_يلد": "pangres.engine.PandasSpecialEngine.upsert_yield",
}

PANGRES_CONSTS = {
    "بانجريس_بانجريس_أنواع_TYPE_تشيكينج": "pangres.pangres_types.TYPE_CHECKING",
}

IMPORT_MODULES = ['pangres', 'pangres.core', 'pangres.engine', 'pangres.examples', 'pangres.exceptions', 'pangres.executor', 'pangres.helpers', 'pangres.logger', 'pangres.pangres_types', 'pangres.transaction', 'pangres.upsert_query', 'pangres.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pangres)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANGRES_HELP = [
    "# pangres - مكتبة pangres للغة APL",
]

_PANGRES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pangres_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANGRES_CONSTS:
        return PANGRES_CONSTS[word]
    if word in PANGRES_FUNCS:
        return PANGRES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANGRES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANGRES_TOKEN.sub(_pangres_replace, text)
