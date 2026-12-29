Last updated: 2026-12-07

# مكتبة pangres للغة APL

مكتبة pangres للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pangres`.

## التثبيت

```
عمار مكتبة تحميل pangres
```

أو من داخل مشروعك:

```apl
استورد pangres
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pangres`، فلازم تكون متسطبة:

```
pip install pangres
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 47، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بانجريس_ترانساكتيون_ترانساكتيون_هاندلير` | `pangres.transaction.TransactionHandler` | دالة |
| `بانجريس_كور_اوبسيرت` | `pangres.core.aupsert` | دالة |
| `بانجريس_كور_وبسيرت` | `pangres.core.upsert` | دالة |
| `بانجريس_لوجير_سجل` | `pangres.logger.log` | دالة |
| `بانجريس_هيلبيرس_فاليدات_تشونكسيز_بارام` | `pangres.helpers.validate_chunksize_param` | دالة |
| `بانجريس_وبسيرت_كويري_وبسيرت_كويري` | `pangres.upsert_query.UpsertQuery` | دالة |
| `بانجريس_وبسيرت_كويري_وبسيرت_كويري_إنشاء_كويري` | `pangres.upsert_query.UpsertQuery.create_query` | دالة |
| `بانجريس_وبسيرت_كويري_وبسيرت_كويري_ايكسيكوت` | `pangres.upsert_query.UpsertQuery.aexecute` | دالة |
| `بانجريس_وبسيرت_كويري_وبسيرت_كويري_يكسيكوت` | `pangres.upsert_query.UpsertQuery.execute` | دالة |
| `بانجريس_وتيلس_ادجوست_تشونكسيز` | `pangres.utils.adjust_chunksize` | دالة |
| `بانجريس_وتيلس_فيكس_بسيكوبج_2_باد_كولس` | `pangres.utils.fix_psycopg2_bad_cols` | دالة |
| `بانجريس_يكسامبليس_دوكس_يكسامبل_تابل` | `pangres.examples.DocsExampleTable` | دالة |
| `بانجريس_يكسيبتيونس_باد_كولومن_ناميس_استثناء` | `pangres.exceptions.BadColumnNamesException` | دالة |
| `بانجريس_يكسيبتيونس_تو_كثير_كولومنس_فور_وبسيرت_استثناء` | `pangres.exceptions.TooManyColumnsForUpsertException` | دالة |
| `بانجريس_يكسيبتيونس_دوبليكات_قيم_ين_فهرس_استثناء` | `pangres.exceptions.DuplicateValuesInIndexException` | دالة |
| `بانجريس_يكسيبتيونس_دوبليكات_لابيلس_استثناء` | `pangres.exceptions.DuplicateLabelsException` | دالة |
| `بانجريس_يكسيبتيونس_ميسينج_فهرس_ليفيل_ين_سقل_استثناء` | `pangres.exceptions.MissingIndexLevelInSqlException` | دالة |
| `بانجريس_يكسيبتيونس_وناميد_فهرس_ليفيلس_استثناء` | `pangres.exceptions.UnnamedIndexLevelsException` | دالة |
| `بانجريس_يكسيبتيونس_يملك_نو_ستشيما_سيستيم_استثناء` | `pangres.exceptions.HasNoSchemaSystemException` | دالة |
| `بانجريس_يكسيكوتور_يكسيكوتور` | `pangres.executor.Executor` | دالة |
| `بانجريس_يكسيكوتور_يكسيكوتور_ايكسيكوت` | `pangres.executor.Executor.aexecute` | دالة |
| `بانجريس_يكسيكوتور_يكسيكوتور_ايكسيكوت_يلد` | `pangres.executor.Executor.aexecute_yield` | دالة |
| `بانجريس_يكسيكوتور_يكسيكوتور_يكسيكوت` | `pangres.executor.Executor.execute` | دالة |
| `بانجريس_يكسيكوتور_يكسيكوتور_يكسيكوت_يلد` | `pangres.executor.Executor.execute_yield` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين` | `pangres.engine.PandasSpecialEngine` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_أضف_جديد_كولومنس` | `pangres.engine.PandasSpecialEngine.add_new_columns` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_إنشاء_تابل_يف_نوت_يكسيستس` | `pangres.engine.PandasSpecialEngine.create_table_if_not_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_إنشاء_ستشيما_يف_نوت_يكسيستس` | `pangres.engine.PandasSpecialEngine.create_schema_if_not_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اتابل_يكسيستس` | `pangres.engine.PandasSpecialEngine.atable_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اجيت_يمبتي_كولومنس` | `pangres.engine.PandasSpecialEngine.aget_empty_columns` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اد_جديد_كولومنس` | `pangres.engine.PandasSpecialEngine.aadd_new_columns` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_ادابت_دتيب_من_يمبتي_دب_كولومنس` | `pangres.engine.PandasSpecialEngine.aadapt_dtype_of_empty_db_columns` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_ادابت_دتيب_من_يمبتي_دب_كولومنس_2` | `pangres.engine.PandasSpecialEngine.adapt_dtype_of_empty_db_columns` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_استشيما_يكسيستس` | `pangres.engine.PandasSpecialEngine.aschema_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اكريت_تابل_يف_نوت_يكسيستس` | `pangres.engine.PandasSpecialEngine.acreate_table_if_not_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اكريت_ستشيما_يف_نوت_يكسيستس` | `pangres.engine.PandasSpecialEngine.acreate_schema_if_not_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اوبسيرت` | `pangres.engine.PandasSpecialEngine.aupsert` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_اوبسيرت_يلد` | `pangres.engine.PandasSpecialEngine.aupsert_yield` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_تابل_يكسيستس` | `pangres.engine.PandasSpecialEngine.table_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_دب_تابل_ستشيما` | `pangres.engine.PandasSpecialEngine.get_db_table_schema` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_دب_كولومنس_ناميس` | `pangres.engine.PandasSpecialEngine.get_db_columns_names` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_يمبتي_كولومنس` | `pangres.engine.PandasSpecialEngine.get_empty_columns` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_يمبتي_كولومنس_جت_سقلا_14` | `pangres.engine.PandasSpecialEngine.get_empty_columns_gt_sqla_14` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_جلب_يمبتي_كولومنس_سقلا_13` | `pangres.engine.PandasSpecialEngine.get_empty_columns_sqla_13` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_ستشيما_يكسيستس` | `pangres.engine.PandasSpecialEngine.schema_exists` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_وبسيرت` | `pangres.engine.PandasSpecialEngine.upsert` | دالة |
| `بانجريس_ينجين_بانداس_سبيسيال_ينجين_وبسيرت_يلد` | `pangres.engine.PandasSpecialEngine.upsert_yield` | دالة |
| `بانجريس_بانجريس_أنواع_TYPE_تشيكينج` | `pangres.pangres_types.TYPE_CHECKING` | ثابت |
