"""مولّد تلقائياً — مكتبة backrefs لـ APL.

مكتبة backrefs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية backrefs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BACKREFS_FUNCS = {
    "باكريفس_بر_بر": "backrefs.bre.Bre",
    "باكريفس_بر_بر_سوب": "backrefs.bre.Bre.sub",
    "باكريفس_بر_بر_سوبف": "backrefs.bre.Bre.subf",
    "باكريفس_بر_بر_سوبفن": "backrefs.bre.Bre.subfn",
    "باكريفس_بر_بر_سوبن": "backrefs.bre.Bre.subn",
    "باكريفس_بر_بر_سيرتش": "backrefs.bre.Bre.search",
    "باكريفس_بر_بر_طابق": "backrefs.bre.Bre.match",
    "باكريفس_بر_بر_فولماتش": "backrefs.bre.Bre.fullmatch",
    "باكريفس_بر_بر_فيندال": "backrefs.bre.Bre.findall",
    "باكريفس_بر_بر_فينديتير": "backrefs.bre.Bre.finditer",
    "باكريفس_بر_بر_قسّم": "backrefs.bre.Bre.split",
    "باكريفس_بر_بر_كومبيل": "backrefs.bre.Bre.compile",
    "باكريفس_بر_بريفيكسماتش": "backrefs.bre.prefixmatch",
    "باكريفس_بر_بورج": "backrefs.bre.purge",
    "باكريفس_بر_سوب": "backrefs.bre.sub",
    "باكريفس_بر_سوبف": "backrefs.bre.subf",
    "باكريفس_بر_سوبفن": "backrefs.bre.subfn",
    "باكريفس_بر_سوبن": "backrefs.bre.subn",
    "باكريفس_بر_سيرتش": "backrefs.bre.search",
    "باكريفس_بر_فولماتش": "backrefs.bre.fullmatch",
    "باكريفس_بر_فيندال": "backrefs.bre.findall",
    "باكريفس_بر_فينديتير": "backrefs.bre.finditer",
    "باكريفس_بر_قسّم": "backrefs.bre.split",
    "باكريفس_بر_كومبيل": "backrefs.bre.compile",
    "باكريفس_بر_كومبيل_ريبلاك": "backrefs.bre.compile_replace",
    "باكريفس_بر_كومبيل_سيرتش": "backrefs.bre.compile_search",
    "باكريفس_بر_يكسباند": "backrefs.bre.expand",
    "باكريفس_بر_يكسباندف": "backrefs.bre.expandf",
    "باكريفس_بريجيكس_بريجيكس": "backrefs.bregex.Bregex",
    "باكريفس_بريجيكس_بريجيكس_سبليتيتير": "backrefs.bregex.Bregex.splititer",
    "باكريفس_بريجيكس_بريجيكس_سوب": "backrefs.bregex.Bregex.sub",
    "باكريفس_بريجيكس_بريجيكس_سوبف": "backrefs.bregex.Bregex.subf",
    "باكريفس_بريجيكس_بريجيكس_سوبفن": "backrefs.bregex.Bregex.subfn",
    "باكريفس_بريجيكس_بريجيكس_سوبن": "backrefs.bregex.Bregex.subn",
    "باكريفس_بريجيكس_بريجيكس_سيرتش": "backrefs.bregex.Bregex.search",
    "باكريفس_بريجيكس_بريجيكس_طابق": "backrefs.bregex.Bregex.match",
    "باكريفس_بريجيكس_بريجيكس_فولماتش": "backrefs.bregex.Bregex.fullmatch",
    "باكريفس_بريجيكس_بريجيكس_فيندال": "backrefs.bregex.Bregex.findall",
    "باكريفس_بريجيكس_بريجيكس_فينديتير": "backrefs.bregex.Bregex.finditer",
    "باكريفس_بريجيكس_بريجيكس_قسّم": "backrefs.bregex.Bregex.split",
    "باكريفس_بريجيكس_بريجيكس_كومبيل": "backrefs.bregex.Bregex.compile",
    "باكريفس_بريجيكس_بريفيكسماتش": "backrefs.bregex.prefixmatch",
    "باكريفس_بريجيكس_بورج": "backrefs.bregex.purge",
    "باكريفس_بريجيكس_سبليتيتير": "backrefs.bregex.splititer",
    "باكريفس_بريجيكس_سوب": "backrefs.bregex.sub",
    "باكريفس_بريجيكس_سوبف": "backrefs.bregex.subf",
    "باكريفس_بريجيكس_سوبفن": "backrefs.bregex.subfn",
    "باكريفس_بريجيكس_سوبن": "backrefs.bregex.subn",
    "باكريفس_بريجيكس_سيرتش": "backrefs.bregex.search",
    "باكريفس_بريجيكس_فولماتش": "backrefs.bregex.fullmatch",
    "باكريفس_بريجيكس_فيندال": "backrefs.bregex.findall",
    "باكريفس_بريجيكس_فينديتير": "backrefs.bregex.finditer",
    "باكريفس_بريجيكس_قسّم": "backrefs.bregex.split",
    "باكريفس_بريجيكس_كومبيل": "backrefs.bregex.compile",
    "باكريفس_بريجيكس_كومبيل_ريبلاك": "backrefs.bregex.compile_replace",
    "باكريفس_بريجيكس_كومبيل_سيرتش": "backrefs.bregex.compile_search",
    "باكريفس_بريجيكس_يكسباند": "backrefs.bregex.expand",
    "باكريفس_بريجيكس_يكسباندف": "backrefs.bregex.expandf",
    "باكريفس_وتيل_باتيرن_خطأ": "backrefs.util.PatternError",
    "باكريفس_وتيل_فورمات_كابتوريس": "backrefs.util.format_captures",
    "باكريفس_وتيل_نص_تكرار": "backrefs.util.StringIter",
    "باكريفس_وتيل_نص_تكرار_ريويند": "backrefs.util.StringIter.rewind",
    "باكريفس_وتيل_نص_تكرار_يتيرنيكست": "backrefs.util.StringIter.iternext",
    "باكريفس_وتيل_وارن_ديبريكاتيد": "backrefs.util.warn_deprecated",
    "باكريفس_وتيل_ونيكود_حرف": "backrefs.util.unicode_char",
    "باكريفس_وتيل_يموتابل": "backrefs.util.Immutable",
    "باكريفس_ونيبروبس_جلب_اج_بروبيرتي": "backrefs.uniprops.get_age_property",
    "باكريفس_ونيبروبس_جلب_بلوك_بروبيرتي": "backrefs.uniprops.get_block_property",
    "باكريفس_ونيبروبس_جلب_بيدي_بروبيرتي": "backrefs.uniprops.get_bidi_property",
    "باكريفس_ونيبروبس_جلب_بيدي_بيريد_براكيت_نوع_بروبيرتي": "backrefs.uniprops.get_bidi_paired_bracket_type_property",
    "باكريفس_ونيبروبس_جلب_بيناري_بروبيرتي": "backrefs.uniprops.get_binary_property",
    "باكريفس_ونيبروبس_جلب_جرافيم_كلوستير_بريك_بروبيرتي": "backrefs.uniprops.get_grapheme_cluster_break_property",
    "باكريفس_ونيبروبس_جلب_جك_بروبيرتي": "backrefs.uniprops.get_gc_property",
    "باكريفس_ونيبروبس_جلب_جوينينج_جمّع_بروبيرتي": "backrefs.uniprops.get_joining_group_property",
    "باكريفس_ونيبروبس_جلب_جوينينج_نوع_بروبيرتي": "backrefs.uniprops.get_joining_type_property",
    "باكريفس_ونيبروبس_جلب_ديكومبوسيتيون_نوع_بروبيرتي": "backrefs.uniprops.get_decomposition_type_property",
    "باكريفس_ونيبروبس_جلب_سطر_بريك_بروبيرتي": "backrefs.uniprops.get_line_break_property",
    "باكريفس_ونيبروبس_جلب_سكريبت_بروبيرتي": "backrefs.uniprops.get_script_property",
    "باكريفس_ونيبروبس_جلب_سكريبت_يكستينسيون_بروبيرتي": "backrefs.uniprops.get_script_extension_property",
    "باكريفس_ونيبروبس_جلب_سينتينك_بريك_بروبيرتي": "backrefs.uniprops.get_sentence_break_property",
    "باكريفس_ونيبروبس_جلب_فيرتيكال_ورينتاتيون_بروبيرتي": "backrefs.uniprops.get_vertical_orientation_property",
    "باكريفس_ونيبروبس_جلب_كانونيكال_كومبينينج_كلاس_بروبيرتي": "backrefs.uniprops.get_canonical_combining_class_property",
    "باكريفس_ونيبروبس_جلب_كلمة_بريك_بروبيرتي": "backrefs.uniprops.get_word_break_property",
    "باكريفس_ونيبروبس_جلب_نفد_كويك_تشيك_بروبيرتي": "backrefs.uniprops.get_nfd_quick_check_property",
    "باكريفس_ونيبروبس_جلب_نفك_كويك_تشيك_بروبيرتي": "backrefs.uniprops.get_nfc_quick_check_property",
    "باكريفس_ونيبروبس_جلب_نفك_كويك_تشيك_بروبيرتي_2": "backrefs.uniprops.get_nfkc_quick_check_property",
    "باكريفس_ونيبروبس_جلب_نفكد_كويك_تشيك_بروبيرتي": "backrefs.uniprops.get_nfkd_quick_check_property",
    "باكريفس_ونيبروبس_جلب_نوميريك_قيمة_بروبيرتي": "backrefs.uniprops.get_numeric_value_property",
    "باكريفس_ونيبروبس_جلب_نوميريك_نوع_بروبيرتي": "backrefs.uniprops.get_numeric_type_property",
    "باكريفس_ونيبروبس_جلب_هانجول_سيلابل_نوع_بروبيرتي": "backrefs.uniprops.get_hangul_syllable_type_property",
    "باكريفس_ونيبروبس_جلب_هل_بروبيرتي": "backrefs.uniprops.get_is_property",
    "باكريفس_ونيبروبس_جلب_ونيكود_بروبيرتي": "backrefs.uniprops.get_unicode_property",
    "باكريفس_ونيبروبس_جلب_ونيكود_بروبيرتي_أجزاء": "backrefs.uniprops.get_unicode_property_parts",
    "باكريفس_ونيبروبس_جلب_يست_اسيان_ويدث_بروبيرتي": "backrefs.uniprops.get_east_asian_width_property",
    "باكريفس_ونيبروبس_جلب_ين_بروبيرتي": "backrefs.uniprops.get_in_property",
    "باكريفس_ونيبروبس_جلب_ينديك_بوسيتيونال_كاتيجوري_بروبيرتي": "backrefs.uniprops.get_indic_positional_category_property",
    "باكريفس_ونيبروبس_جلب_ينديك_سيلابيك_كاتيجوري_بروبيرتي": "backrefs.uniprops.get_indic_syllabic_category_property",
    "باكريفس_ونيبروبس_فمت_نص": "backrefs.uniprops.fmt_string",
}

BACKREFS_CONSTS = {
    "باكريفس_بر_A": "backrefs.bre.A",
    "باكريفس_بر_ASCII": "backrefs.bre.ASCII",
    "باكريفس_بر_DEBUG": "backrefs.bre.DEBUG",
    "باكريفس_بر_I": "backrefs.bre.I",
    "باكريفس_بر_L": "backrefs.bre.L",
    "باكريفس_بر_M": "backrefs.bre.M",
    "باكريفس_بر_S": "backrefs.bre.S",
    "باكريفس_بر_U": "backrefs.bre.U",
    "باكريفس_بر_X": "backrefs.bre.X",
    "باكريفس_بر_دوتال": "backrefs.bre.DOTALL",
    "باكريفس_بر_فورمات": "backrefs.bre.FORMAT",
    "باكريفس_بر_فيربوس": "backrefs.bre.VERBOSE",
    "باكريفس_بر_لغة": "backrefs.bre.LOCALE",
    "باكريفس_بر_مولتيلين": "backrefs.bre.MULTILINE",
    "باكريفس_بر_ونيكود": "backrefs.bre.UNICODE",
    "باكريفس_بر_يجنوريكاس": "backrefs.bre.IGNORECASE",
    "باكريفس_بريجيكس_A": "backrefs.bregex.A",
    "باكريفس_بريجيكس_ASCII": "backrefs.bregex.ASCII",
    "باكريفس_بريجيكس_B": "backrefs.bregex.B",
    "باكريفس_بريجيكس_D": "backrefs.bregex.D",
    "باكريفس_بريجيكس_DEBUG": "backrefs.bregex.DEBUG",
    "باكريفس_بريجيكس_E": "backrefs.bregex.E",
    "باكريفس_بريجيكس_F": "backrefs.bregex.F",
    "باكريفس_بريجيكس_I": "backrefs.bregex.I",
    "باكريفس_بريجيكس_L": "backrefs.bregex.L",
    "باكريفس_بريجيكس_M": "backrefs.bregex.M",
    "باكريفس_بريجيكس_P": "backrefs.bregex.P",
    "باكريفس_بريجيكس_POSIX": "backrefs.bregex.POSIX",
    "باكريفس_بريجيكس_R": "backrefs.bregex.R",
    "باكريفس_بريجيكس_S": "backrefs.bregex.S",
    "باكريفس_بريجيكس_U": "backrefs.bregex.U",
    "باكريفس_بريجيكس_V0": "backrefs.bregex.V0",
    "باكريفس_بريجيكس_V1": "backrefs.bregex.V1",
    "باكريفس_بريجيكس_W": "backrefs.bregex.W",
    "باكريفس_بريجيكس_WORD": "backrefs.bregex.WORD",
    "باكريفس_بريجيكس_X": "backrefs.bregex.X",
    "باكريفس_بريجيكس_اعكس": "backrefs.bregex.REVERSE",
    "باكريفس_بريجيكس_افتراضي_فيرسيون": "backrefs.bregex.DEFAULT_VERSION",
    "باكريفس_بريجيكس_بيستماتش": "backrefs.bregex.BESTMATCH",
    "باكريفس_بريجيكس_دوتال": "backrefs.bregex.DOTALL",
    "باكريفس_بريجيكس_فورمات": "backrefs.bregex.FORMAT",
    "باكريفس_بريجيكس_فولكاس": "backrefs.bregex.FULLCASE",
    "باكريفس_بريجيكس_فيربوس": "backrefs.bregex.VERBOSE",
    "باكريفس_بريجيكس_فيرسيون0": "backrefs.bregex.VERSION0",
    "باكريفس_بريجيكس_فيرسيون1": "backrefs.bregex.VERSION1",
    "باكريفس_بريجيكس_لغة": "backrefs.bregex.LOCALE",
    "باكريفس_بريجيكس_مولتيلين": "backrefs.bregex.MULTILINE",
    "باكريفس_بريجيكس_ونيكود": "backrefs.bregex.UNICODE",
    "باكريفس_بريجيكس_يجنوريكاس": "backrefs.bregex.IGNORECASE",
    "باكريفس_بريجيكس_ينهانسيماتش": "backrefs.bregex.ENHANCEMATCH",
    "باكريفس_وتيل_FMT_ATTR": "backrefs.util.FMT_ATTR",
    "باكريفس_وتيل_FMT_CONV": "backrefs.util.FMT_CONV",
    "باكريفس_وتيل_FMT_FIELD": "backrefs.util.FMT_FIELD",
    "باكريفس_وتيل_FMT_INDEX": "backrefs.util.FMT_INDEX",
    "باكريفس_وتيل_FMT_SPEC": "backrefs.util.FMT_SPEC",
    "باكريفس_وتيل_PY311": "backrefs.util.PY311",
    "باكريفس_وتيل_PY312": "backrefs.util.PY312",
    "باكريفس_ونيبروبس_ASCII_RANGE": "backrefs.uniprops.ASCII_RANGE",
    "باكريفس_ونيبروبس_MODE_ASCII": "backrefs.uniprops.MODE_ASCII",
    "باكريفس_ونيبروبس_MODE_نورمال": "backrefs.uniprops.MODE_NORMAL",
    "باكريفس_ونيبروبس_MODE_ونيكود": "backrefs.uniprops.MODE_UNICODE",
    "باكريفس_ونيبروبس_ونيكود_RANGE": "backrefs.uniprops.UNICODE_RANGE",
}

IMPORT_MODULES = ['backrefs', 'backrefs.bre', 'backrefs.bregex', 'backrefs.uniprops', 'backrefs.util']
IMPORT_CHECK = r"(?<![\w.])(?:backrefs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BACKREFS_HELP = [
    "# backrefs - مكتبة backrefs للغة APL",
]

_BACKREFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _backrefs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BACKREFS_CONSTS:
        return BACKREFS_CONSTS[word]
    if word in BACKREFS_FUNCS:
        return BACKREFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BACKREFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BACKREFS_TOKEN.sub(_backrefs_replace, text)
