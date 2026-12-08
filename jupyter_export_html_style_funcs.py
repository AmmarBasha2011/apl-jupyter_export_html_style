"""مولّد تلقائياً — مكتبة jupyter_export_html_style لـ APL.

مكتبة jupyter_export_html_style للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_export_html_style، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_EXPORT_HTML_STYLE_FUNCS = {
    "جوبيتير_يكسبورت_هتمل_ستيل_بريبروسيسور_ستيل_بريبروسيسور": "jupyter_export_html_style.preprocessor.StylePreprocessor",
    "جوبيتير_يكسبورت_هتمل_ستيل_بريبروسيسور_ستيل_بريبروسيسور_بريبروسيس": "jupyter_export_html_style.preprocessor.StylePreprocessor.preprocess",
    "جوبيتير_يكسبورت_هتمل_ستيل_بريبروسيسور_ستيل_بريبروسيسور_بريبروسيس_سيل": "jupyter_export_html_style.preprocessor.StylePreprocessor.preprocess_cell",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_سليديس_ستيليد_سليديس_يكسبورتير": "jupyter_export_html_style.exporters.slides.StyledSlidesExporter",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_سليديس_ستيليد_سليديس_يكسبورتير_فروم_نوتيبوك_نود": "jupyter_export_html_style.exporters.slides.StyledSlidesExporter.from_notebook_node",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_هتمل_ستيليد_HTML_يكسبورتير": "jupyter_export_html_style.exporters.html.StyledHTMLExporter",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_هتمل_ستيليد_HTML_يكسبورتير_فروم_نوتيبوك_نود": "jupyter_export_html_style.exporters.html.StyledHTMLExporter.from_notebook_node",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_ويبدف_ستيليد_ويب_PDF_يكسبورتير": "jupyter_export_html_style.exporters.webpdf.StyledWebPDFExporter",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_ويبدف_ستيليد_ويب_PDF_يكسبورتير_شغّل_بليوريغت": "jupyter_export_html_style.exporters.webpdf.StyledWebPDFExporter.run_playwright",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_ويبدف_ستيليد_ويب_PDF_يكسبورتير_فروم_نوتيبوك_نود": "jupyter_export_html_style.exporters.webpdf.StyledWebPDFExporter.from_notebook_node",
}

JUPYTER_EXPORT_HTML_STYLE_CONSTS = {
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_ويبدف_IS_نوافذ": "jupyter_export_html_style.exporters.webpdf.IS_WINDOWS",
    "جوبيتير_يكسبورت_هتمل_ستيل_يكسبورتيرس_ويبدف_بليوريغت_ينستاليد": "jupyter_export_html_style.exporters.webpdf.PLAYWRIGHT_INSTALLED",
}

IMPORT_MODULES = ['jupyter_export_html_style', 'jupyter_export_html_style.exporters.html', 'jupyter_export_html_style.exporters.slides', 'jupyter_export_html_style.exporters.webpdf', 'jupyter_export_html_style.preprocessor']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_export_html_style)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_EXPORT_HTML_STYLE_HELP = [
    "# jupyter_export_html_style - مكتبة jupyter_export_html_style للغة APL",
]

_JUPYTER_EXPORT_HTML_STYLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_export_html_style_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_EXPORT_HTML_STYLE_CONSTS:
        return JUPYTER_EXPORT_HTML_STYLE_CONSTS[word]
    if word in JUPYTER_EXPORT_HTML_STYLE_FUNCS:
        return JUPYTER_EXPORT_HTML_STYLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_EXPORT_HTML_STYLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_EXPORT_HTML_STYLE_TOKEN.sub(_jupyter_export_html_style_replace, text)
