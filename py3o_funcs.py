"""مولّد تلقائياً — مكتبة py3o لـ APL.

مكتبة py3o للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py3o، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY3O_FUNCS = {
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اري": "py3o.template.data_struct.Py3oArray",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اري_ريندير": "py3o.template.data_struct.Py3oArray.render",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_استدعاء": "py3o.template.data_struct.Py3oCall",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_استدعاء_جلب_صف": "py3o.template.data_struct.Py3oCall.get_tuple",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_استدعاء_ونباك": "py3o.template.data_struct.Py3oCall.unpack",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اسم": "py3o.template.data_struct.Py3oName",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_اسم_ريندير": "py3o.template.data_struct.Py3oName.render",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_بويلتين": "py3o.template.data_struct.Py3oBuiltin",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_بويلتين_فروم_اسم": "py3o.template.data_struct.Py3oBuiltin.from_name",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_بيانات_خطأ": "py3o.template.data_struct.Py3oDataError",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_دومي": "py3o.template.data_struct.Py3oDummy",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_كونتينير": "py3o.template.data_struct.Py3oContainer",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_كونتينير_جلب_صف": "py3o.template.data_struct.Py3oContainer.get_tuple",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_مودول": "py3o.template.data_struct.Py3oModule",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_مودول_ريندير": "py3o.template.data_struct.Py3oModule.render",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت": "py3o.template.data_struct.Py3oObject",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_جلب_حجم": "py3o.template.data_struct.Py3oObject.get_size",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_جلب_صف": "py3o.template.data_struct.Py3oObject.get_tuple",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_جلب_مفتاح": "py3o.template.data_struct.Py3oObject.get_key",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_رجيت": "py3o.template.data_struct.Py3oObject.rget",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_روبدات": "py3o.template.data_struct.Py3oObject.rupdate",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_ريندير": "py3o.template.data_struct.Py3oObject.render",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_ريندير_تشيلدرين": "py3o.template.data_struct.Py3oObject.render_children",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_وبجيكت_ونباك": "py3o.template.data_struct.Py3oObject.unpack",
    "بي_3_و_تيمبلات_بيانات_ستروكت_بي_3_و_ينوميرات": "py3o.template.data_struct.Py3oEnumerate",
    "بي_3_و_تيمبلات_مين_تيمبلات": "py3o.template.main.Template",
    "بي_3_و_تيمبلات_مين_تيمبلات_أضف_أساس_بيانات_إلى_تيمبلات": "py3o.template.main.Template.add_base_data_to_template",
    "بي_3_و_تيمبلات_مين_تيمبلات_ابلي_فاريابل_نوع_ين_سيلس": "py3o.template.main.Template.apply_variable_type_in_cells",
    "بي_3_و_تيمبلات_مين_تيمبلات_احذف_سوفت_بريكس": "py3o.template.main.Template.remove_soft_breaks",
    "بي_3_و_تيمبلات_مين_تيمبلات_استثناء": "py3o.template.main.TemplateException",
    "بي_3_و_تيمبلات_مين_تيمبلات_جد_يماج_فراميس": "py3o.template.main.Template.find_image_frames",
    "بي_3_و_تيمبلات_مين_تيمبلات_جد_ينستروكتيونس": "py3o.template.main.Template.find_instructions",
    "بي_3_و_تيمبلات_مين_تيمبلات_جلب_كل_وسير_بيثون_يكسبريسيون": "py3o.template.main.Template.get_all_user_python_expression",
    "بي_3_و_تيمبلات_مين_تيمبلات_جلب_وسير_فاريابليس": "py3o.template.main.Template.get_user_variables",
    "بي_3_و_تيمبلات_مين_تيمبلات_جلب_وسير_ينستروكتيونس": "py3o.template.main.Template.get_user_instructions",
    "بي_3_و_تيمبلات_مين_تيمبلات_ريندير": "py3o.template.main.Template.render",
    "بي_3_و_تيمبلات_مين_تيمبلات_ريندير_تري": "py3o.template.main.Template.render_tree",
    "بي_3_و_تيمبلات_مين_تيمبلات_ريندير_فلو": "py3o.template.main.Template.render_flow",
    "بي_3_و_تيمبلات_مين_تيمبلات_ضبط_يماج_بيانات": "py3o.template.main.Template.set_image_data",
    "بي_3_و_تيمبلات_مين_تيمبلات_ضبط_يماج_مسار": "py3o.template.main.Template.set_image_path",
    "بي_3_و_تيمبلات_مين_تيمبلات_فاليدات_لينك": "py3o.template.main.Template.validate_link",
    "بي_3_و_تيمبلات_مين_تيمبلات_كونفيرت_بي_3_و_إلى_بيثون_است": "py3o.template.main.Template.convert_py3o_to_python_ast",
    "بي_3_و_تيمبلات_مين_تيمبلات_هاندل_دراو_فرام": "py3o.template.main.Template.handle_draw_frame",
    "بي_3_و_تيمبلات_مين_تيمبلات_هاندل_لينك": "py3o.template.main.Template.handle_link",
    "بي_3_و_تيمبلات_مين_جلب_سوفت_بريكس": "py3o.template.main.get_soft_breaks",
    "بي_3_و_تيمبلات_مين_جلب_فار_كوريسبوندينج_ودس_نوع": "py3o.template.main.get_var_corresponding_ods_type",
    "بي_3_و_تيمبلات_مين_جلب_قائمة_ترانسفورمير": "py3o.template.main.get_list_transformer",
    "بي_3_و_تيمبلات_مين_جلب_كل_بيثون_يكسبريسيون": "py3o.template.main.get_all_python_expression",
    "بي_3_و_تيمبلات_مين_جلب_وسير_فيلدس": "py3o.template.main.get_user_fields",
    "بي_3_و_تيمبلات_مين_جلب_يماج_فراميس": "py3o.template.main.get_image_frames",
    "بي_3_و_تيمبلات_مين_جلب_ينستروكتيونس": "py3o.template.main.get_instructions",
    "بي_3_و_تيمبلات_مين_ديتيكت_كيب_باونداري": "py3o.template.main.detect_keep_boundary",
    "بي_3_و_تيمبلات_مين_فرام_ينجيكتور": "py3o.template.main.FrameInjector",
    "بي_3_و_تيمبلات_مين_فورمات_اماونت": "py3o.template.main.format_amount",
    "بي_3_و_تيمبلات_مين_فورمات_تاريخ": "py3o.template.main.format_date",
    "بي_3_و_تيمبلات_مين_فورمات_تاريخ_ووقت": "py3o.template.main.format_datetime",
    "بي_3_و_تيمبلات_مين_فورمات_كورينسي": "py3o.template.main.format_currency",
    "بي_3_و_تيمبلات_مين_فورمات_لغة": "py3o.template.main.format_locale",
    "بي_3_و_تيمبلات_مين_فورمات_مولتيلين": "py3o.template.main.format_multiline",
    "بي_3_و_تيمبلات_مين_موف_سيبلينجس": "py3o.template.main.move_siblings",
    "بي_3_و_تيمبلات_مين_نص_تيمبلات": "py3o.template.main.TextTemplate",
    "بي_3_و_تيمبلات_مين_نص_تيمبلات_ريندير": "py3o.template.main.TextTemplate.render",
    "بي_3_و_تيمبلات_مين_يماج_ينجيكتور": "py3o.template.main.ImageInjector",
    "بي_3_و_تيمبلات_هيلبيرس_است_2_تري": "py3o.template.helpers.ast2tree",
    "بي_3_و_تيمبلات_هيلبيرس_بفورمات_است": "py3o.template.helpers.pformat_ast",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور": "py3o.template.helpers.Py3oConvertor",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_بيند_تارجيت": "py3o.template.helpers.Py3oConvertor.bind_target",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_ضبط_آخر_عنصر": "py3o.template.helpers.Py3oConvertor.set_last_item",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت": "py3o.template.helpers.Py3oConvertor.visit",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_اتريبوت": "py3o.template.helpers.Py3oConvertor.visit_attribute",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_استدعاء": "py3o.template.helpers.Py3oConvertor.visit_call",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_اسم": "py3o.template.helpers.Py3oConvertor.visit_name",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_باس": "py3o.template.helpers.Py3oConvertor.visit_pass",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_صف": "py3o.template.helpers.Py3oConvertor.visit_tuple",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_ضبط": "py3o.template.helpers.Py3oConvertor.visit_set",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_فور": "py3o.template.helpers.Py3oConvertor.visit_for",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_قائمة": "py3o.template.helpers.Py3oConvertor.visit_list",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_كومبار": "py3o.template.helpers.Py3oConvertor.visit_compare",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_كيورد": "py3o.template.helpers.Py3oConvertor.visit_keyword",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_مودول": "py3o.template.helpers.Py3oConvertor.visit_module",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_نص": "py3o.template.helpers.Py3oConvertor.visit_str",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_يف": "py3o.template.helpers.Py3oConvertor.visit_if",
    "بي_3_و_تيمبلات_هيلبيرس_بي_3_و_كونفيرتور_فيسيت_يكسبر": "py3o.template.helpers.Py3oConvertor.visit_expr",
}

PY3O_CONSTS = {
    "بي_3_و_تيمبلات_مين_ISO_DATE_فورمات": "py3o.template.main.ISO_DATE_FORMAT",
    "بي_3_و_تيمبلات_مين_ISO_تاريخ_ووقت_فورمات": "py3o.template.main.ISO_DATETIME_FORMAT",
    "بي_3_و_تيمبلات_مين_PY3O_URI": "py3o.template.main.PY3O_URI",
    "بي_3_و_تيمبلات_مين_XML_NS": "py3o.template.main.XML_NS",
    "بي_3_و_تيمبلات_مين_جينشي_URI": "py3o.template.main.GENSHI_URI",
    "بي_3_و_تيمبلات_مين_ريجيكسب_URI": "py3o.template.main.REGEXP_URI",
    "بي_3_و_تيمبلات_مين_مانيفيست": "py3o.template.main.MANIFEST",
    "بي_3_و_تيمبلات_هيلبيرس_PY3O_مودول_KEY": "py3o.template.helpers.PY3O_MODULE_KEY",
}

IMPORT_MODULES = ['py3o', 'py3o.template.data_struct', 'py3o.template.helpers', 'py3o.template.main']
IMPORT_CHECK = r"(?<![\w.])(?:py3o)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY3O_HELP = [
    "# py3o - مكتبة py3o للغة APL",
]

_PY3O_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py3o_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY3O_CONSTS:
        return PY3O_CONSTS[word]
    if word in PY3O_FUNCS:
        return PY3O_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY3O_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY3O_TOKEN.sub(_py3o_replace, text)
