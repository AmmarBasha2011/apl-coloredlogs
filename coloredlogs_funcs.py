"""مولّد تلقائياً — مكتبة coloredlogs لـ APL.

سجلات ملونة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coloredlogs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLOREDLOGS_FUNCS = {
    "لوج_ملون_ادجوست_ليفيل": "coloredlogs.adjust_level",
    "لوج_ملون_اسم_نورماليزير": "coloredlogs.NameNormalizer",
    "لوج_ملون_اسم_نورماليزير_جلب": "coloredlogs.NameNormalizer.get",
    "لوج_ملون_اسم_نورماليزير_نورماليز_اسم": "coloredlogs.NameNormalizer.normalize_name",
    "لوج_ملون_اسم_نورماليزير_نورماليز_مفاتيح": "coloredlogs.NameNormalizer.normalize_keys",
    "لوج_ملون_اوتو_ينستال": "coloredlogs.auto_install",
    "لوج_ملون_بارس_ينكوديد_ستيليس": "coloredlogs.parse_encoded_styles",
    "لوج_ملون_باسيك_فورماتير": "coloredlogs.BasicFormatter",
    "لوج_ملون_باسيك_فورماتير_فورمات_وقت": "coloredlogs.BasicFormatter.formatTime",
    "لوج_ملون_بروجرام_اسم_صفّي": "coloredlogs.ProgramNameFilter",
    "لوج_ملون_بروجرام_اسم_صفّي_صفّي": "coloredlogs.ProgramNameFilter.filter",
    "لوج_ملون_بروجرام_اسم_صفّي_ينستال": "coloredlogs.ProgramNameFilter.install",
    "لوج_ملون_تشيك_ستيل": "coloredlogs.check_style",
    "لوج_ملون_جد_بروجرام_اسم": "coloredlogs.find_program_name",
    "لوج_ملون_جد_ديفينيد_ليفيلس": "coloredlogs.find_defined_levels",
    "لوج_ملون_جد_ليفيل_الياسيس": "coloredlogs.find_level_aliases",
    "لوج_ملون_جد_هاندلير": "coloredlogs.find_handler",
    "لوج_ملون_جد_هوستنام": "coloredlogs.find_hostname",
    "لوج_ملون_جد_وسيرنام": "coloredlogs.find_username",
    "لوج_ملون_جلب_ليفيل": "coloredlogs.get_level",
    "لوج_ملون_ديكريس_فيربوسيتي": "coloredlogs.decrease_verbosity",
    "لوج_ملون_ديمو_ديمونسترات_كولوريد_تسجيل": "coloredlogs.demo.demonstrate_colored_logging",
    "لوج_ملون_ريبلاك_هاندلير": "coloredlogs.replace_handler",
    "لوج_ملون_ستاندارد_خطأ_هاندلير": "coloredlogs.StandardErrorHandler",
    "لوج_ملون_سيسلوج_جد_سيسلوج_ادريس": "coloredlogs.syslog.find_syslog_address",
    "لوج_ملون_سيسلوج_سيستيم_تسجيل": "coloredlogs.syslog.SystemLogging",
    "لوج_ملون_سيسلوج_طابق_سيسلوج_هاندلير": "coloredlogs.syslog.match_syslog_handler",
    "لوج_ملون_سيسلوج_كونيكت_إلى_سيسلوج": "coloredlogs.syslog.connect_to_syslog",
    "لوج_ملون_سيسلوج_هل_سيسلوج_سوبورتيد": "coloredlogs.syslog.is_syslog_supported",
    "لوج_ملون_سيسلوج_ينابل_سيستيم_تسجيل": "coloredlogs.syslog.enable_system_logging",
    "لوج_ملون_ضبط_ليفيل": "coloredlogs.set_level",
    "لوج_ملون_طابق_تدفق_هاندلير": "coloredlogs.match_stream_handler",
    "لوج_ملون_فورمات_نص_بارسير": "coloredlogs.FormatStringParser",
    "لوج_ملون_فورمات_نص_بارسير_جلب_أزواج": "coloredlogs.FormatStringParser.get_pairs",
    "لوج_ملون_فورمات_نص_بارسير_جلب_باتيرن": "coloredlogs.FormatStringParser.get_pattern",
    "لوج_ملون_فورمات_نص_بارسير_جلب_توكينس": "coloredlogs.FormatStringParser.get_tokens",
    "لوج_ملون_فورمات_نص_بارسير_جلب_فيلد_ناميس": "coloredlogs.FormatStringParser.get_field_names",
    "لوج_ملون_فورمات_نص_بارسير_جلب_مجمّع_أزواج": "coloredlogs.FormatStringParser.get_grouped_pairs",
    "لوج_ملون_فورمات_نص_بارسير_يحتوي_فيلد": "coloredlogs.FormatStringParser.contains_field",
    "لوج_ملون_فورمات_نص_توكين": "coloredlogs.FormatStringToken",
    "لوج_ملون_كولوريد_فورماتير": "coloredlogs.ColoredFormatter",
    "لوج_ملون_كولوريد_فورماتير_فورمات": "coloredlogs.ColoredFormatter.format",
    "لوج_ملون_كولوريد_فورماتير_كولوريز_فورمات": "coloredlogs.ColoredFormatter.colorize_format",
    "لوج_ملون_ليفيل_إلى_رقم": "coloredlogs.level_to_number",
    "لوج_ملون_هل_فيربوس": "coloredlogs.is_verbose",
    "لوج_ملون_هوست_اسم_صفّي": "coloredlogs.HostNameFilter",
    "لوج_ملون_هوست_اسم_صفّي_صفّي": "coloredlogs.HostNameFilter.filter",
    "لوج_ملون_هوست_اسم_صفّي_ينستال": "coloredlogs.HostNameFilter.install",
    "لوج_ملون_والك_بروباجاتيون_تري": "coloredlogs.walk_propagation_tree",
    "لوج_ملون_وسير_اسم_صفّي": "coloredlogs.UserNameFilter",
    "لوج_ملون_وسير_اسم_صفّي_صفّي": "coloredlogs.UserNameFilter.filter",
    "لوج_ملون_وسير_اسم_صفّي_ينستال": "coloredlogs.UserNameFilter.install",
    "لوج_ملون_يمبتي": "coloredlogs.Empty",
    "لوج_ملون_ينستال": "coloredlogs.install",
    "لوج_ملون_ينكريس_فيربوسيتي": "coloredlogs.increase_verbosity",
}

COLOREDLOGS_CONSTS = {
    "لوج_ملون_افتراضي_DATE_فورمات": "coloredlogs.DEFAULT_DATE_FORMAT",
    "لوج_ملون_افتراضي_LOG_LEVEL": "coloredlogs.DEFAULT_LOG_LEVEL",
    "لوج_ملون_افتراضي_LOG_فورمات": "coloredlogs.DEFAULT_LOG_FORMAT",
    "لوج_ملون_افتراضي_فورمات_STYLE": "coloredlogs.DEFAULT_FORMAT_STYLE",
    "لوج_ملون_ديمو_DEMO_DELAY": "coloredlogs.demo.DEMO_DELAY",
    "لوج_ملون_سيسلوج_LOG_ديفيك_UNIX": "coloredlogs.syslog.LOG_DEVICE_UNIX",
    "لوج_ملون_سيسلوج_LOG_ديفيك_ماكوسكس": "coloredlogs.syslog.LOG_DEVICE_MACOSX",
    "لوج_ملون_سيسلوج_افتراضي_LOG_LEVEL": "coloredlogs.syslog.DEFAULT_LOG_LEVEL",
    "لوج_ملون_سيسلوج_افتراضي_LOG_فورمات": "coloredlogs.syslog.DEFAULT_LOG_FORMAT",
}

IMPORT_MODULES = ['coloredlogs', 'coloredlogs.demo', 'coloredlogs.syslog']
IMPORT_CHECK = r"(?<![\w.])(?:coloredlogs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLOREDLOGS_HELP = [
    "# coloredlogs - سجلات ملونة",
]

_COLOREDLOGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coloredlogs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLOREDLOGS_CONSTS:
        return COLOREDLOGS_CONSTS[word]
    if word in COLOREDLOGS_FUNCS:
        return COLOREDLOGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLOREDLOGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLOREDLOGS_TOKEN.sub(_coloredlogs_replace, text)
