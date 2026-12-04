"""مولّد تلقائياً — مكتبة pdfkit لـ APL.

مكتبة pdfkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdfkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDFKIT_FUNCS = {
    "بدفكيت_ابي_فروم_ملف": "pdfkit.api.from_file",
    "بدفكيت_ابي_فروم_نص": "pdfkit.api.from_string",
    "بدفكيت_ابي_فروم_ورل": "pdfkit.api.from_url",
    "بدفكيت_ابي_كونفيجوراتيون": "pdfkit.api.configuration",
    "بدفكيت_بدفكيت_PDF_كيت": "pdfkit.pdfkit.PDFKit",
    "بدفكيت_بدفكيت_PDF_كيت_إلى_بدف": "pdfkit.pdfkit.PDFKit.to_pdf",
    "بدفكيت_بدفكيت_PDF_كيت_كوماند": "pdfkit.pdfkit.PDFKit.command",
    "بدفكيت_بدفكيت_PDF_كيت_هاندل_خطأ": "pdfkit.pdfkit.PDFKit.handle_error",
    "بدفكيت_ساورك_ساورك": "pdfkit.source.Source",
    "بدفكيت_ساورك_ساورك_إلى_س": "pdfkit.source.Source.to_s",
    "بدفكيت_ساورك_ساورك_تشيك_فيليس": "pdfkit.source.Source.checkFiles",
    "بدفكيت_ساورك_ساورك_هل_ملف": "pdfkit.source.Source.isFile",
    "بدفكيت_ساورك_ساورك_هل_ملف_وبج": "pdfkit.source.Source.isFileObj",
    "بدفكيت_ساورك_ساورك_هل_نص": "pdfkit.source.Source.isString",
    "بدفكيت_ساورك_ساورك_هل_ورل": "pdfkit.source.Source.isUrl",
}

PDFKIT_CONSTS = {
}

IMPORT_MODULES = ['pdfkit', 'pdfkit.api', 'pdfkit.configuration', 'pdfkit.pdfkit', 'pdfkit.source']
IMPORT_CHECK = r"(?<![\w.])(?:pdfkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDFKIT_HELP = [
    "# pdfkit - مكتبة pdfkit للغة APL",
]

_PDFKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdfkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDFKIT_CONSTS:
        return PDFKIT_CONSTS[word]
    if word in PDFKIT_FUNCS:
        return PDFKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDFKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDFKIT_TOKEN.sub(_pdfkit_replace, text)
