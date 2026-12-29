Last updated: 2026-12-15

# مكتبة py3o للغة APL

مكتبة py3o للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py3o`.

## التثبيت

```
عمار مكتبة تحميل py3o
```

أو من داخل مشروعك:

```apl
استورد py3o
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py3o`، فلازم تكون متسطبة:

```
pip install py3o-template
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 83، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اري` | `py3o.template.data_struct.Py3oArray` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اري_ريندير` | `py3o.template.data_struct.Py3oArray.render` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_استدعاء` | `py3o.template.data_struct.Py3oCall` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_استدعاء_جلب_صف` | `py3o.template.data_struct.Py3oCall.get_tuple` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_استدعاء_ونباك` | `py3o.template.data_struct.Py3oCall.unpack` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اسم` | `py3o.template.data_struct.Py3oName` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اسم_ريندير` | `py3o.template.data_struct.Py3oName.render` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_بويلتين` | `py3o.template.data_struct.Py3oBuiltin` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_بويلتين_فروم_اسم` | `py3o.template.data_struct.Py3oBuiltin.from_name` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_بيانات_خطأ` | `py3o.template.data_struct.Py3oDataError` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_دومي` | `py3o.template.data_struct.Py3oDummy` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_كونتينير` | `py3o.template.data_struct.Py3oContainer` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_كونتينير_جلب_صف` | `py3o.template.data_struct.Py3oContainer.get_tuple` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_مودول` | `py3o.template.data_struct.Py3oModule` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_مودول_ريندير` | `py3o.template.data_struct.Py3oModule.render` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت` | `py3o.template.data_struct.Py3oObject` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_جلب_حجم` | `py3o.template.data_struct.Py3oObject.get_size` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_جلب_صف` | `py3o.template.data_struct.Py3oObject.get_tuple` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_جلب_مفتاح` | `py3o.template.data_struct.Py3oObject.get_key` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_رجيت` | `py3o.template.data_struct.Py3oObject.rget` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_روبدات` | `py3o.template.data_struct.Py3oObject.rupdate` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_ريندير` | `py3o.template.data_struct.Py3oObject.render` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_ريندير_تشيلدرين` | `py3o.template.data_struct.Py3oObject.render_children` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_ونباك` | `py3o.template.data_struct.Py3oObject.unpack` | دالة |
| `بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_ينوميرات` | `py3o.template.data_struct.Py3oEnumerate` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات` | `py3o.template.main.Template` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_أضف_أساس_بيانات_إلى_تيمبلات` | `py3o.template.main.Template.add_base_data_to_template` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_ابلي_فاريابل_نوع_ين_سيلس` | `py3o.template.main.Template.apply_variable_type_in_cells` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_احذف_سوفت_بريكس` | `py3o.template.main.Template.remove_soft_breaks` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_استثناء` | `py3o.template.main.TemplateException` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_جد_يماج_فراميس` | `py3o.template.main.Template.find_image_frames` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_جد_ينستروكتيونس` | `py3o.template.main.Template.find_instructions` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_جلب_كل_وسير_بيثون_يكسبريسيون` | `py3o.template.main.Template.get_all_user_python_expression` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_جلب_وسير_فاريابليس` | `py3o.template.main.Template.get_user_variables` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_جلب_وسير_ينستروكتيونس` | `py3o.template.main.Template.get_user_instructions` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_ريندير` | `py3o.template.main.Template.render` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_ريندير_تري` | `py3o.template.main.Template.render_tree` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_ريندير_فلو` | `py3o.template.main.Template.render_flow` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_ضبط_يماج_بيانات` | `py3o.template.main.Template.set_image_data` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_ضبط_يماج_مسار` | `py3o.template.main.Template.set_image_path` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_فاليدات_لينك` | `py3o.template.main.Template.validate_link` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_كونفيرت_بي_3_و_إلى_بيثون_است` | `py3o.template.main.Template.convert_py3o_to_python_ast` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_هاندل_دراو_فرام` | `py3o.template.main.Template.handle_draw_frame` | دالة |
| `بي_3_و_تيمبلات_مين_تيمبلات_هاندل_لينك` | `py3o.template.main.Template.handle_link` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_سوفت_بريكس` | `py3o.template.main.get_soft_breaks` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_فار_كوريسبوندينج_ودس_نوع` | `py3o.template.main.get_var_corresponding_ods_type` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_قائمة_ترانسفورمير` | `py3o.template.main.get_list_transformer` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_كل_بيثون_يكسبريسيون` | `py3o.template.main.get_all_python_expression` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_وسير_فيلدس` | `py3o.template.main.get_user_fields` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_يماج_فراميس` | `py3o.template.main.get_image_frames` | دالة |
| `بي_3_و_تيمبلات_مين_جلب_ينستروكتيونس` | `py3o.template.main.get_instructions` | دالة |
| `بي_3_و_تيمبلات_مين_ديتيكت_كيب_باونداري` | `py3o.template.main.detect_keep_boundary` | دالة |
| `بي_3_و_تيمبلات_مين_فرام_ينجيكتور` | `py3o.template.main.FrameInjector` | دالة |
| `بي_3_و_تيمبلات_مين_فورمات_اماونت` | `py3o.template.main.format_amount` | دالة |
| `بي_3_و_تيمبلات_مين_فورمات_تاريخ` | `py3o.template.main.format_date` | دالة |
| `بي_3_و_تيمبلات_مين_فورمات_تاريخ_ووقت` | `py3o.template.main.format_datetime` | دالة |
| `بي_3_و_تيمبلات_مين_فورمات_كورينسي` | `py3o.template.main.format_currency` | دالة |
| `بي_3_و_تيمبلات_مين_فورمات_لغة` | `py3o.template.main.format_locale` | دالة |
| `بي_3_و_تيمبلات_مين_فورمات_مولتيلين` | `py3o.template.main.format_multiline` | دالة |
| `بي_3_و_تيمبلات_مين_موف_سيبلينجس` | `py3o.template.main.move_siblings` | دالة |
| `بي_3_و_تيمبلات_مين_نص_تيمبلات` | `py3o.template.main.TextTemplate` | دالة |
| `بي_3_و_تيمبلات_مين_نص_تيمبلات_ريندير` | `py3o.template.main.TextTemplate.render` | دالة |
| `بي_3_و_تيمبلات_مين_يماج_ينجيكتور` | `py3o.template.main.ImageInjector` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_است_2_تري` | `py3o.template.helpers.ast2tree` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بفورمات_است` | `py3o.template.helpers.pformat_ast` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور` | `py3o.template.helpers.Py3oConvertor` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_بيند_تارجيت` | `py3o.template.helpers.Py3oConvertor.bind_target` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_ضبط_آخر_عنصر` | `py3o.template.helpers.Py3oConvertor.set_last_item` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت` | `py3o.template.helpers.Py3oConvertor.visit` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_اتريبوت` | `py3o.template.helpers.Py3oConvertor.visit_attribute` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_استدعاء` | `py3o.template.helpers.Py3oConvertor.visit_call` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_اسم` | `py3o.template.helpers.Py3oConvertor.visit_name` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_باس` | `py3o.template.helpers.Py3oConvertor.visit_pass` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_صف` | `py3o.template.helpers.Py3oConvertor.visit_tuple` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_ضبط` | `py3o.template.helpers.Py3oConvertor.visit_set` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_فور` | `py3o.template.helpers.Py3oConvertor.visit_for` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_قائمة` | `py3o.template.helpers.Py3oConvertor.visit_list` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_كومبار` | `py3o.template.helpers.Py3oConvertor.visit_compare` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_كيورد` | `py3o.template.helpers.Py3oConvertor.visit_keyword` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_مودول` | `py3o.template.helpers.Py3oConvertor.visit_module` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_نص` | `py3o.template.helpers.Py3oConvertor.visit_str` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_يف` | `py3o.template.helpers.Py3oConvertor.visit_if` | دالة |
| `بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_يكسبر` | `py3o.template.helpers.Py3oConvertor.visit_expr` | دالة |
| `بي_3_و_تيمبلات_مين_ISO_DATE_فورمات` | `py3o.template.main.ISO_DATE_FORMAT` | ثابت |
| `بي_3_و_تيمبلات_مين_ISO_تاريخ_ووقت_فورمات` | `py3o.template.main.ISO_DATETIME_FORMAT` | ثابت |
| `بي_3_و_تيمبلات_مين_PY3O_URI` | `py3o.template.main.PY3O_URI` | ثابت |
| `بي_3_و_تيمبلات_مين_XML_NS` | `py3o.template.main.XML_NS` | ثابت |
| `بي_3_و_تيمبلات_مين_جينشي_URI` | `py3o.template.main.GENSHI_URI` | ثابت |
| `بي_3_و_تيمبلات_مين_ريجيكسب_URI` | `py3o.template.main.REGEXP_URI` | ثابت |
| `بي_3_و_تيمبلات_مين_مانيفيست` | `py3o.template.main.MANIFEST` | ثابت |
| `بي_3_و_تيمبلات_هيلبيرس_PY3O_مودول_KEY` | `py3o.template.helpers.PY3O_MODULE_KEY` | ثابت |
