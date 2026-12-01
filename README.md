# مكتبة coloredlogs للغة APL

سجلات ملونة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `coloredlogs`.

## التثبيت

```
عمار مكتبة تحميل coloredlogs
```

أو من داخل مشروعك:

```apl
استورد coloredlogs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `coloredlogs`، فلازم تكون متسطبة:

```
pip install coloredlogs
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 55، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوج_ملون_ادجوست_ليفيل` | `coloredlogs.adjust_level` | دالة |
| `لوج_ملون_اسم_نورماليزير` | `coloredlogs.NameNormalizer` | دالة |
| `لوج_ملون_اسم_نورماليزير_جلب` | `coloredlogs.NameNormalizer.get` | دالة |
| `لوج_ملون_اسم_نورماليزير_نورماليز_اسم` | `coloredlogs.NameNormalizer.normalize_name` | دالة |
| `لوج_ملون_اسم_نورماليزير_نورماليز_مفاتيح` | `coloredlogs.NameNormalizer.normalize_keys` | دالة |
| `لوج_ملون_اوتو_ينستال` | `coloredlogs.auto_install` | دالة |
| `لوج_ملون_بارس_ينكوديد_ستيليس` | `coloredlogs.parse_encoded_styles` | دالة |
| `لوج_ملون_باسيك_فورماتير` | `coloredlogs.BasicFormatter` | دالة |
| `لوج_ملون_باسيك_فورماتير_فورمات_وقت` | `coloredlogs.BasicFormatter.formatTime` | دالة |
| `لوج_ملون_بروجرام_اسم_صفّي` | `coloredlogs.ProgramNameFilter` | دالة |
| `لوج_ملون_بروجرام_اسم_صفّي_صفّي` | `coloredlogs.ProgramNameFilter.filter` | دالة |
| `لوج_ملون_بروجرام_اسم_صفّي_ينستال` | `coloredlogs.ProgramNameFilter.install` | دالة |
| `لوج_ملون_تشيك_ستيل` | `coloredlogs.check_style` | دالة |
| `لوج_ملون_جد_بروجرام_اسم` | `coloredlogs.find_program_name` | دالة |
| `لوج_ملون_جد_ديفينيد_ليفيلس` | `coloredlogs.find_defined_levels` | دالة |
| `لوج_ملون_جد_ليفيل_الياسيس` | `coloredlogs.find_level_aliases` | دالة |
| `لوج_ملون_جد_هاندلير` | `coloredlogs.find_handler` | دالة |
| `لوج_ملون_جد_هوستنام` | `coloredlogs.find_hostname` | دالة |
| `لوج_ملون_جد_وسيرنام` | `coloredlogs.find_username` | دالة |
| `لوج_ملون_جلب_ليفيل` | `coloredlogs.get_level` | دالة |
| `لوج_ملون_ديكريس_فيربوسيتي` | `coloredlogs.decrease_verbosity` | دالة |
| `لوج_ملون_ديمو_ديمونسترات_كولوريد_تسجيل` | `coloredlogs.demo.demonstrate_colored_logging` | دالة |
| `لوج_ملون_ريبلاك_هاندلير` | `coloredlogs.replace_handler` | دالة |
| `لوج_ملون_ستاندارد_خطأ_هاندلير` | `coloredlogs.StandardErrorHandler` | دالة |
| `لوج_ملون_سيسلوج_جد_سيسلوج_ادريس` | `coloredlogs.syslog.find_syslog_address` | دالة |
| `لوج_ملون_سيسلوج_سيستيم_تسجيل` | `coloredlogs.syslog.SystemLogging` | دالة |
| `لوج_ملون_سيسلوج_طابق_سيسلوج_هاندلير` | `coloredlogs.syslog.match_syslog_handler` | دالة |
| `لوج_ملون_سيسلوج_كونيكت_إلى_سيسلوج` | `coloredlogs.syslog.connect_to_syslog` | دالة |
| `لوج_ملون_سيسلوج_هل_سيسلوج_سوبورتيد` | `coloredlogs.syslog.is_syslog_supported` | دالة |
| `لوج_ملون_سيسلوج_ينابل_سيستيم_تسجيل` | `coloredlogs.syslog.enable_system_logging` | دالة |
| `لوج_ملون_ضبط_ليفيل` | `coloredlogs.set_level` | دالة |
| `لوج_ملون_طابق_تدفق_هاندلير` | `coloredlogs.match_stream_handler` | دالة |
| `لوج_ملون_فورمات_نص_بارسير` | `coloredlogs.FormatStringParser` | دالة |
| `لوج_ملون_فورمات_نص_بارسير_جلب_أزواج` | `coloredlogs.FormatStringParser.get_pairs` | دالة |
| `لوج_ملون_فورمات_نص_بارسير_جلب_باتيرن` | `coloredlogs.FormatStringParser.get_pattern` | دالة |
| `لوج_ملون_فورمات_نص_بارسير_جلب_توكينس` | `coloredlogs.FormatStringParser.get_tokens` | دالة |
| `لوج_ملون_فورمات_نص_بارسير_جلب_فيلد_ناميس` | `coloredlogs.FormatStringParser.get_field_names` | دالة |
| `لوج_ملون_فورمات_نص_بارسير_جلب_مجمّع_أزواج` | `coloredlogs.FormatStringParser.get_grouped_pairs` | دالة |
| `لوج_ملون_فورمات_نص_بارسير_يحتوي_فيلد` | `coloredlogs.FormatStringParser.contains_field` | دالة |
| `لوج_ملون_فورمات_نص_توكين` | `coloredlogs.FormatStringToken` | دالة |
| `لوج_ملون_كولوريد_فورماتير` | `coloredlogs.ColoredFormatter` | دالة |
| `لوج_ملون_كولوريد_فورماتير_فورمات` | `coloredlogs.ColoredFormatter.format` | دالة |
| `لوج_ملون_كولوريد_فورماتير_كولوريز_فورمات` | `coloredlogs.ColoredFormatter.colorize_format` | دالة |
| `لوج_ملون_ليفيل_إلى_رقم` | `coloredlogs.level_to_number` | دالة |
| `لوج_ملون_هل_فيربوس` | `coloredlogs.is_verbose` | دالة |
| `لوج_ملون_هوست_اسم_صفّي` | `coloredlogs.HostNameFilter` | دالة |
| `لوج_ملون_هوست_اسم_صفّي_صفّي` | `coloredlogs.HostNameFilter.filter` | دالة |
| `لوج_ملون_هوست_اسم_صفّي_ينستال` | `coloredlogs.HostNameFilter.install` | دالة |
| `لوج_ملون_والك_بروباجاتيون_تري` | `coloredlogs.walk_propagation_tree` | دالة |
| `لوج_ملون_وسير_اسم_صفّي` | `coloredlogs.UserNameFilter` | دالة |
| `لوج_ملون_وسير_اسم_صفّي_صفّي` | `coloredlogs.UserNameFilter.filter` | دالة |
| `لوج_ملون_وسير_اسم_صفّي_ينستال` | `coloredlogs.UserNameFilter.install` | دالة |
| `لوج_ملون_يمبتي` | `coloredlogs.Empty` | دالة |
| `لوج_ملون_ينستال` | `coloredlogs.install` | دالة |
| `لوج_ملون_ينكريس_فيربوسيتي` | `coloredlogs.increase_verbosity` | دالة |
| `لوج_ملون_افتراضي_DATE_فورمات` | `coloredlogs.DEFAULT_DATE_FORMAT` | ثابت |
| `لوج_ملون_افتراضي_LOG_LEVEL` | `coloredlogs.DEFAULT_LOG_LEVEL` | ثابت |
| `لوج_ملون_افتراضي_LOG_فورمات` | `coloredlogs.DEFAULT_LOG_FORMAT` | ثابت |
| `لوج_ملون_افتراضي_فورمات_STYLE` | `coloredlogs.DEFAULT_FORMAT_STYLE` | ثابت |
| `لوج_ملون_ديمو_DEMO_DELAY` | `coloredlogs.demo.DEMO_DELAY` | ثابت |
| `لوج_ملون_سيسلوج_LOG_ديفيك_UNIX` | `coloredlogs.syslog.LOG_DEVICE_UNIX` | ثابت |
| `لوج_ملون_سيسلوج_LOG_ديفيك_ماكوسكس` | `coloredlogs.syslog.LOG_DEVICE_MACOSX` | ثابت |
| `لوج_ملون_سيسلوج_افتراضي_LOG_LEVEL` | `coloredlogs.syslog.DEFAULT_LOG_LEVEL` | ثابت |
| `لوج_ملون_سيسلوج_افتراضي_LOG_فورمات` | `coloredlogs.syslog.DEFAULT_LOG_FORMAT` | ثابت |
