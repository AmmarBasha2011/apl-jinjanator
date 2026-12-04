"""مولّد تلقائياً — مكتبة jinjanator لـ APL.

مكتبة jinjanator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jinjanator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JINJANATOR_FUNCS = {
    "جينجاناتور_فورماتس_INI_فورمات": "jinjanator.formats.INIFormat",
    "جينجاناتور_فورماتس_INI_فورمات_بارس": "jinjanator.formats.INIFormat.parse",
    "جينجاناتور_فورماتس_JSON_فورمات": "jinjanator.formats.JSONFormat",
    "جينجاناتور_فورماتس_JSON_فورمات_بارس": "jinjanator.formats.JSONFormat.parse",
    "جينجاناتور_فورماتس_YAML_فورمات": "jinjanator.formats.YAMLFormat",
    "جينجاناتور_فورماتس_YAML_فورمات_بارس": "jinjanator.formats.YAMLFormat.parse",
    "جينجاناتور_فورماتس_بلوجين_فورماتس": "jinjanator.formats.plugin_formats",
    "جينجاناتور_فورماتس_ينف_فورمات": "jinjanator.formats.EnvFormat",
    "جينجاناتور_فورماتس_ينف_فورمات_بارس": "jinjanator.formats.EnvFormat.parse",
    "جينجاناتور_فيلتيرس_بلوجين_جلوبالس": "jinjanator.filters.plugin_globals",
    "جينجاناتور_فيلتيرس_بلوجين_فيلتيرس": "jinjanator.filters.plugin_filters",
    "جينجاناتور_فيلتيرس_ينف": "jinjanator.filters.env",
    "جينجاناتور_كلي_بارس_ارجس": "jinjanator.cli.parse_args",
    "جينجاناتور_كلي_برينت_فيرسيون_معلومات": "jinjanator.cli.print_version_info",
    "جينجاناتور_كلي_جلب_هوك_كاليرس": "jinjanator.cli.get_hook_callers",
    "جينجاناتور_كلي_جينجا_2_تيمبلات_رينديرير": "jinjanator.cli.Jinja2TemplateRenderer",
    "جينجاناتور_كلي_جينجا_2_تيمبلات_رينديرير_ريندير": "jinjanator.cli.Jinja2TemplateRenderer.render",
    "جينجاناتور_كلي_ريندير_كوماند": "jinjanator.cli.render_command",
    "جينجاناتور_كلي_فاليدات_فورمات_خيارات": "jinjanator.cli.validate_format_options",
    "جينجاناتور_كلي_فريد_ستور": "jinjanator.cli.UniqueStore",
    "جينجاناتور_كلي_فيرسيون_اكتيون": "jinjanator.cli.VersionAction",
    "جينجاناتور_كلي_ملف_مسار_لودير": "jinjanator.cli.FilePathLoader",
    "جينجاناتور_كلي_ملف_مسار_لودير_جلب_ساورك": "jinjanator.cli.FilePathLoader.get_source",
    "جينجاناتور_كلي_مين": "jinjanator.cli.main",
    "جينجاناتور_كوستوميز_أضف_ارجس": "jinjanator.customize.add_args",
    "جينجاناتور_كوستوميز_ابلي": "jinjanator.customize.apply",
    "جينجاناتور_كوستوميز_ريجيستير_تيستس": "jinjanator.customize.register_tests",
    "جينجاناتور_كوستوميز_ريجيستير_فيلتيرس": "jinjanator.customize.register_filters",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول": "jinjanator.customize.CustomizationModule",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_التير_كونتيكست": "jinjanator.customize.CustomizationModule.alter_context",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_ج_2_ينفيرونمينت": "jinjanator.customize.CustomizationModule.j2_environment",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_ج_2_ينفيرونمينت_بارامس": "jinjanator.customize.CustomizationModule.j2_environment_params",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_فروم_ملف": "jinjanator.customize.CustomizationModule.from_file",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_يكسترا_تيستس": "jinjanator.customize.CustomizationModule.extra_tests",
    "جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_يكسترا_فيلتيرس": "jinjanator.customize.CustomizationModule.extra_filters",
    "جينجاناتور_كوستوميز_يمب_حمّل_ساورك": "jinjanator.customize.imp_load_source",
    "جينجاناتور_كوستوميز_يمبورت_تيستس": "jinjanator.customize.import_tests",
    "جينجاناتور_كوستوميز_يمبورت_فونكتيونس": "jinjanator.customize.import_functions",
    "جينجاناتور_كوستوميز_يمبورت_فيلتيرس": "jinjanator.customize.import_filters",
    "جينجاناتور_كونتيكست_اقرأ_كونتيكست_بيانات": "jinjanator.context.read_context_data",
}

JINJANATOR_CONSTS = {
}

IMPORT_MODULES = ['jinjanator', 'jinjanator.cli', 'jinjanator.context', 'jinjanator.customize', 'jinjanator.filters', 'jinjanator.formats']
IMPORT_CHECK = r"(?<![\w.])(?:jinjanator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JINJANATOR_HELP = [
    "# jinjanator - مكتبة jinjanator للغة APL",
]

_JINJANATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jinjanator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JINJANATOR_CONSTS:
        return JINJANATOR_CONSTS[word]
    if word in JINJANATOR_FUNCS:
        return JINJANATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JINJANATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JINJANATOR_TOKEN.sub(_jinjanator_replace, text)
