Last updated: 2026-12-04

# مكتبة jinjanator للغة APL

مكتبة jinjanator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jinjanator`.

## التثبيت

```
عمار مكتبة تحميل jinjanator
```

أو من داخل مشروعك:

```apl
استورد jinjanator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jinjanator`، فلازم تكون متسطبة:

```
pip install jinjanator
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جينجاناتور_فورماتس_INI_فورمات` | `jinjanator.formats.INIFormat` | دالة |
| `جينجاناتور_فورماتس_INI_فورمات_بارس` | `jinjanator.formats.INIFormat.parse` | دالة |
| `جينجاناتور_فورماتس_JSON_فورمات` | `jinjanator.formats.JSONFormat` | دالة |
| `جينجاناتور_فورماتس_JSON_فورمات_بارس` | `jinjanator.formats.JSONFormat.parse` | دالة |
| `جينجاناتور_فورماتس_YAML_فورمات` | `jinjanator.formats.YAMLFormat` | دالة |
| `جينجاناتور_فورماتس_YAML_فورمات_بارس` | `jinjanator.formats.YAMLFormat.parse` | دالة |
| `جينجاناتور_فورماتس_بلوجين_فورماتس` | `jinjanator.formats.plugin_formats` | دالة |
| `جينجاناتور_فورماتس_ينف_فورمات` | `jinjanator.formats.EnvFormat` | دالة |
| `جينجاناتور_فورماتس_ينف_فورمات_بارس` | `jinjanator.formats.EnvFormat.parse` | دالة |
| `جينجاناتور_فيلتيرس_بلوجين_جلوبالس` | `jinjanator.filters.plugin_globals` | دالة |
| `جينجاناتور_فيلتيرس_بلوجين_فيلتيرس` | `jinjanator.filters.plugin_filters` | دالة |
| `جينجاناتور_فيلتيرس_ينف` | `jinjanator.filters.env` | دالة |
| `جينجاناتور_كلي_بارس_ارجس` | `jinjanator.cli.parse_args` | دالة |
| `جينجاناتور_كلي_برينت_فيرسيون_معلومات` | `jinjanator.cli.print_version_info` | دالة |
| `جينجاناتور_كلي_جلب_هوك_كاليرس` | `jinjanator.cli.get_hook_callers` | دالة |
| `جينجاناتور_كلي_جينجا_2_تيمبلات_رينديرير` | `jinjanator.cli.Jinja2TemplateRenderer` | دالة |
| `جينجاناتور_كلي_جينجا_2_تيمبلات_رينديرير_ريندير` | `jinjanator.cli.Jinja2TemplateRenderer.render` | دالة |
| `جينجاناتور_كلي_ريندير_كوماند` | `jinjanator.cli.render_command` | دالة |
| `جينجاناتور_كلي_فاليدات_فورمات_خيارات` | `jinjanator.cli.validate_format_options` | دالة |
| `جينجاناتور_كلي_فريد_ستور` | `jinjanator.cli.UniqueStore` | دالة |
| `جينجاناتور_كلي_فيرسيون_اكتيون` | `jinjanator.cli.VersionAction` | دالة |
| `جينجاناتور_كلي_ملف_مسار_لودير` | `jinjanator.cli.FilePathLoader` | دالة |
| `جينجاناتور_كلي_ملف_مسار_لودير_جلب_ساورك` | `jinjanator.cli.FilePathLoader.get_source` | دالة |
| `جينجاناتور_كلي_مين` | `jinjanator.cli.main` | دالة |
| `جينجاناتور_كوستوميز_أضف_ارجس` | `jinjanator.customize.add_args` | دالة |
| `جينجاناتور_كوستوميز_ابلي` | `jinjanator.customize.apply` | دالة |
| `جينجاناتور_كوستوميز_ريجيستير_تيستس` | `jinjanator.customize.register_tests` | دالة |
| `جينجاناتور_كوستوميز_ريجيستير_فيلتيرس` | `jinjanator.customize.register_filters` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول` | `jinjanator.customize.CustomizationModule` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_التير_كونتيكست` | `jinjanator.customize.CustomizationModule.alter_context` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_ج_2_ينفيرونمينت` | `jinjanator.customize.CustomizationModule.j2_environment` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_ج_2_ينفيرونمينت_بارامس` | `jinjanator.customize.CustomizationModule.j2_environment_params` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_فروم_ملف` | `jinjanator.customize.CustomizationModule.from_file` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_يكسترا_تيستس` | `jinjanator.customize.CustomizationModule.extra_tests` | دالة |
| `جينجاناتور_كوستوميز_كوستوميزاتيون_مودول_يكسترا_فيلتيرس` | `jinjanator.customize.CustomizationModule.extra_filters` | دالة |
| `جينجاناتور_كوستوميز_يمب_حمّل_ساورك` | `jinjanator.customize.imp_load_source` | دالة |
| `جينجاناتور_كوستوميز_يمبورت_تيستس` | `jinjanator.customize.import_tests` | دالة |
| `جينجاناتور_كوستوميز_يمبورت_فونكتيونس` | `jinjanator.customize.import_functions` | دالة |
| `جينجاناتور_كوستوميز_يمبورت_فيلتيرس` | `jinjanator.customize.import_filters` | دالة |
| `جينجاناتور_كونتيكست_اقرأ_كونتيكست_بيانات` | `jinjanator.context.read_context_data` | دالة |
