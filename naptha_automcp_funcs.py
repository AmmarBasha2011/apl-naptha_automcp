"""مولّد تلقائياً — مكتبة naptha_automcp لـ APL.

مكتبة automcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية automcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAPTHA_AUTOMCP_FUNCS = {
    "اوتومكب_ادابتيرس_بيدانتيك_إنشاء_بيدانتيك_ادابتير": "automcp.adapters.pydantic.create_pydantic_adapter",
    "اوتومكب_ادابتيرس_كريوي_إنشاء_كريوي_ادابتير": "automcp.adapters.crewai.create_crewai_adapter",
    "اوتومكب_ادابتيرس_لانجراف_إنشاء_لانجراف_ادابتير": "automcp.adapters.langgraph.create_langgraph_adapter",
    "اوتومكب_ادابتيرس_مكب_اجينت_إنشاء_مكب_اجينت_ادابتير": "automcp.adapters.mcp_agent.create_mcp_agent_adapter",
    "اوتومكب_ادابتيرس_وتيلس_ينسور_سيرياليزابل": "automcp.adapters.utils.ensure_serializable",
    "اوتومكب_كلي_إنشاء_مكب_سيرفير_ملف": "automcp.cli.create_mcp_server_file",
    "اوتومكب_كلي_حمّل_افيلابل_فراميوركس": "automcp.cli.load_available_frameworks",
    "اوتومكب_كلي_سيرف_كوماند": "automcp.cli.serve_command",
    "اوتومكب_كلي_مين": "automcp.cli.main",
    "اوتومكب_كلي_ينيت_كوماند": "automcp.cli.init_command",
}

NAPTHA_AUTOMCP_CONSTS = {
}

IMPORT_MODULES = ['automcp', 'automcp.adapters.crewai', 'automcp.adapters.langgraph', 'automcp.adapters.mcp_agent', 'automcp.adapters.pydantic', 'automcp.adapters.utils', 'automcp.cli']
IMPORT_CHECK = r"(?<![\w.])(?:automcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAPTHA_AUTOMCP_HELP = [
    "# naptha_automcp - مكتبة automcp للغة APL",
]

_NAPTHA_AUTOMCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _naptha_automcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAPTHA_AUTOMCP_CONSTS:
        return NAPTHA_AUTOMCP_CONSTS[word]
    if word in NAPTHA_AUTOMCP_FUNCS:
        return NAPTHA_AUTOMCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAPTHA_AUTOMCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAPTHA_AUTOMCP_TOKEN.sub(_naptha_automcp_replace, text)
