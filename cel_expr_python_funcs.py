"""مولّد تلقائياً — مكتبة cel_expr_python لـ APL.

مكتبة cel_expr_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cel_expr_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CEL_EXPR_PYTHON_FUNCS = {
    "سيل_يكسبر_بيثون_سيل_اكتيفاتيون": "cel_expr_python.cel.Activation",
    "سيل_يكسبر_بيثون_سيل_خيارات": "cel_expr_python.cel.Options",
    "سيل_يكسبر_بيثون_سيل_سيل_يكستينسيون": "cel_expr_python.cel.CelExtension",
    "سيل_يكسبر_بيثون_سيل_سيل_يكستينسيون_أساس": "cel_expr_python.cel.CelExtensionBase",
    "سيل_يكسبر_بيثون_سيل_فونكتيون": "cel_expr_python.cel.Function",
    "سيل_يكسبر_بيثون_سيل_فونكتيون_ديكل": "cel_expr_python.cel.FunctionDecl",
    "سيل_يكسبر_بيثون_سيل_قيمة": "cel_expr_python.cel.Value",
    "سيل_يكسبر_بيثون_سيل_قيمة_بلين_قيمة": "cel_expr_python.cel.Value.plain_value",
    "سيل_يكسبر_بيثون_سيل_قيمة_قيمة": "cel_expr_python.cel.Value.value",
    "سيل_يكسبر_بيثون_سيل_قيمة_نوع": "cel_expr_python.cel.Value.type",
    "سيل_يكسبر_بيثون_سيل_نوع": "cel_expr_python.cel.Type",
    "سيل_يكسبر_بيثون_سيل_نوع_اسم": "cel_expr_python.cel.Type.name",
    "سيل_يكسبر_بيثون_سيل_نوع_طبّق": "cel_expr_python.cel.Type.Map",
    "سيل_يكسبر_بيثون_سيل_نوع_قائمة": "cel_expr_python.cel.Type.List",
    "سيل_يكسبر_بيثون_سيل_نوع_مجرد_نوع": "cel_expr_python.cel.Type.AbstractType",
    "سيل_يكسبر_بيثون_سيل_نوع_نوع": "cel_expr_python.cel.Type.Type",
    "سيل_يكسبر_بيثون_سيل_نوع_هل_اسيجنابل_فروم": "cel_expr_python.cel.Type.is_assignable_from",
    "سيل_يكسبر_بيثون_سيل_نوع_هل_ميساج": "cel_expr_python.cel.Type.is_message",
    "سيل_يكسبر_بيثون_سيل_وفيرلود": "cel_expr_python.cel.Overload",
    "سيل_يكسبر_بيثون_سيل_يكسبريسيون": "cel_expr_python.cel.Expression",
    "سيل_يكسبر_بيثون_سيل_يكسبريسيون_ريتورن_نوع": "cel_expr_python.cel.Expression.return_type",
    "سيل_يكسبر_بيثون_سيل_يكسبريسيون_سيرياليز": "cel_expr_python.cel.Expression.serialize",
    "سيل_يكسبر_بيثون_سيل_يكسبريسيون_كونتينير": "cel_expr_python.cel.ExpressionContainer",
    "سيل_يكسبر_بيثون_سيل_يكسبريسيون_كونتينير_كونتينير": "cel_expr_python.cel.ExpressionContainer.container",
    "سيل_يكسبر_بيثون_سيل_يكسبريسيون_يفال": "cel_expr_python.cel.Expression.eval",
    "سيل_يكسبر_بيثون_سيل_ينف": "cel_expr_python.cel.Env",
    "سيل_يكسبر_بيثون_سيل_ينف_إعداد": "cel_expr_python.cel.Env.config",
    "سيل_يكسبر_بيثون_سيل_ينف_إعداد_2": "cel_expr_python.cel.EnvConfig",
    "سيل_يكسبر_بيثون_سيل_ينف_إعداد_إلى_يامل": "cel_expr_python.cel.EnvConfig.to_yaml",
    "سيل_يكسبر_بيثون_سيل_ينف_اكتيفاتيون": "cel_expr_python.cel.Env.Activation",
    "سيل_يكسبر_بيثون_سيل_ينف_خيارات": "cel_expr_python.cel.Env.options",
    "سيل_يكسبر_بيثون_سيل_ينف_ديسيرياليز": "cel_expr_python.cel.Env.deserialize",
    "سيل_يكسبر_بيثون_سيل_ينف_كومبيل": "cel_expr_python.cel.Env.compile",
}

CEL_EXPR_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['cel_expr_python', 'cel_expr_python.cel']
IMPORT_CHECK = r"(?<![\w.])(?:cel_expr_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CEL_EXPR_PYTHON_HELP = [
    "# cel_expr_python - مكتبة cel_expr_python للغة APL",
]

_CEL_EXPR_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cel_expr_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CEL_EXPR_PYTHON_CONSTS:
        return CEL_EXPR_PYTHON_CONSTS[word]
    if word in CEL_EXPR_PYTHON_FUNCS:
        return CEL_EXPR_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CEL_EXPR_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CEL_EXPR_PYTHON_TOKEN.sub(_cel_expr_python_replace, text)
