"""مولّد تلقائياً — مكتبة hwl_stdlib لـ APL.

مكتبة stdlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stdlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HWL_STDLIB_FUNCS = {
    "ستدليب_ستدليب_أضف_بوسينيس_ساعات": "stdlib.stdlib.add_business_hours",
    "ستدليب_ستدليب_جلب_أول_يوم_من_شهر": "stdlib.stdlib.get_first_day_of_month",
    "ستدليب_ستدليب_جلب_أيام_ين_شهر": "stdlib.stdlib.get_days_in_month",
    "ستدليب_ستدليب_جلب_اج": "stdlib.stdlib.get_age",
    "ستدليب_ستدليب_جلب_بيمينت_تيرمس": "stdlib.stdlib.get_payment_terms",
    "ستدليب_ستدليب_جلب_تودي_يوم": "stdlib.stdlib.get_today_day",
    "ستدليب_ستدليب_جلب_سيسونال_ميساج": "stdlib.stdlib.get_seasonal_message",
    "ستدليب_ستدليب_جلب_شيبينج_ميتريكس": "stdlib.stdlib.get_shipping_metrics",
    "ستدليب_ستدليب_جلب_عشوائي_كولور": "stdlib.stdlib.get_random_color",
    "ستدليب_ستدليب_جلب_كاونتريس": "stdlib.stdlib.get_countries",
    "ستدليب_ستدليب_جلب_كورينت_تيميستامب": "stdlib.stdlib.get_current_timestamp",
    "ستدليب_ستدليب_جلب_كورينسيس": "stdlib.stdlib.get_currencies",
    "ستدليب_ستدليب_جلب_ملف_حجم": "stdlib.stdlib.get_file_size",
    "ستدليب_ستدليب_جلب_وسير_تيميستامب": "stdlib.stdlib.get_user_timestamp",
    "ستدليب_ستدليب_جلب_وقت_فرق": "stdlib.stdlib.get_time_difference",
    "ستدليب_ستدليب_جلب_ويكدي_رقم": "stdlib.stdlib.get_weekday_number",
    "ستدليب_ستدليب_جلب_يوم_فروم_نص": "stdlib.stdlib.get_day_from_string",
    "ستدليب_ستدليب_جلب_يوم_من_سنة": "stdlib.stdlib.get_day_of_year",
    "ستدليب_ستدليب_جينيرات_عشوائي_نص": "stdlib.stdlib.generate_random_string",
    "ستدليب_ستدليب_جينيرات_فريد_فيلينام": "stdlib.stdlib.generate_unique_filename",
    "ستدليب_ستدليب_جينيرات_هاشيد_باسقورد": "stdlib.stdlib.generate_hashed_passqord",
    "ستدليب_ستدليب_جينيرات_ويد": "stdlib.stdlib.generate_uuid",
    "ستدليب_ستدليب_فاليدات_يميل": "stdlib.stdlib.validate_email",
    "ستدليب_ستدليب_كونفيرت_تيميزون": "stdlib.stdlib.convert_timezone",
    "ستدليب_ستدليب_هل_ويكيند": "stdlib.stdlib.is_weekend",
    "ستدليب_ستدليب_هيلب": "stdlib.stdlib.help",
    "ستدليب_ستدليب_يكستراكت_دومين_فروم_يميل": "stdlib.stdlib.extract_domain_from_email",
}

HWL_STDLIB_CONSTS = {
}

IMPORT_MODULES = ['stdlib', 'stdlib.stdlib']
IMPORT_CHECK = r"(?<![\w.])(?:stdlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HWL_STDLIB_HELP = [
    "# hwl_stdlib - مكتبة stdlib للغة APL",
]

_HWL_STDLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hwl_stdlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HWL_STDLIB_CONSTS:
        return HWL_STDLIB_CONSTS[word]
    if word in HWL_STDLIB_FUNCS:
        return HWL_STDLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HWL_STDLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HWL_STDLIB_TOKEN.sub(_hwl_stdlib_replace, text)
