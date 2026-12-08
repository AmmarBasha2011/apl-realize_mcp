"""مولّد تلقائياً — مكتبة realize_mcp لـ APL.

مكتبة realize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية realize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REALIZE_MCP_FUNCS = {
    "ريليز_إعداد_إعداد": "realize.config.Config",
    "ريليز_إعداد_إعداد_فاليدات_كلينت_سيكريت": "realize.config.Config.validate_client_secret",
    "ريليز_إعداد_إعداد_فاليدات_كلينت_يد": "realize.config.Config.validate_client_id",
    "ريليز_اوث_ريليز_اوث": "realize.auth.RealizeAuth",
    "ريليز_اوث_ريليز_اوث_جلب_اوث_توكين": "realize.auth.RealizeAuth.get_auth_token",
    "ريليز_اوث_ريليز_اوث_جلب_اوث_هيدير": "realize.auth.RealizeAuth.get_auth_header",
    "ريليز_اوث_ريليز_اوث_جلب_توكين_ديتيلس": "realize.auth.RealizeAuth.get_token_details",
    "ريليز_تولس_اكاونت_هاندليرس_سيرتش_اكاونتس": "realize.tools.account_handlers.search_accounts",
    "ريليز_تولس_اوث_هاندليرس_جلب_اوث_توكين": "realize.tools.auth_handlers.get_auth_token",
    "ريليز_تولس_اوث_هاندليرس_جلب_توكين_ديتيلس": "realize.tools.auth_handlers.get_token_details",
    "ريليز_تولس_ريبورت_هاندليرس_جلب_توب_كامبيجن_كونتينت_ريبورت": "realize.tools.report_handlers.get_top_campaign_content_report",
    "ريليز_تولس_ريبورت_هاندليرس_جلب_كامبيجن_بريكدون_ريبورت": "realize.tools.report_handlers.get_campaign_breakdown_report",
    "ريليز_تولس_ريبورت_هاندليرس_جلب_كامبيجن_سيت_يوم_بريكدون_ريبورت": "realize.tools.report_handlers.get_campaign_site_day_breakdown_report",
    "ريليز_تولس_ريبورت_هاندليرس_جلب_كامبيجن_هيستوري_ريبورت": "realize.tools.report_handlers.get_campaign_history_report",
    "ريليز_تولس_ريجيستري_جلب_تول_كاتيجوريس": "realize.tools.registry.get_tool_categories",
    "ريليز_تولس_ريجيستري_جلب_تولس_حسب_كاتيجوري": "realize.tools.registry.get_tools_by_category",
    "ريليز_تولس_ريجيستري_جلب_كل_تولس": "realize.tools.registry.get_all_tools",
    "ريليز_تولس_كامبيجن_هاندليرس_جلب_كامبيجن": "realize.tools.campaign_handlers.get_campaign",
    "ريليز_تولس_كامبيجن_هاندليرس_جلب_كامبيجن_عناصر": "realize.tools.campaign_handlers.get_campaign_items",
    "ريليز_تولس_كامبيجن_هاندليرس_جلب_كامبيجن_عنصر": "realize.tools.campaign_handlers.get_campaign_item",
    "ريليز_تولس_كامبيجن_هاندليرس_جلب_كل_كامبيجنس": "realize.tools.campaign_handlers.get_all_campaigns",
    "ريليز_تولس_وتيلس_ساف_جلب": "realize.tools.utils.safe_get",
    "ريليز_تولس_وتيلس_فاليدات_اكاونت_يد": "realize.tools.utils.validate_account_id",
    "ريليز_تولس_وتيلس_فورمات_ريسبونس": "realize.tools.utils.format_response",
    "ريليز_تولس_وتيلس_فورمات_ريسبونس_اس_كسف": "realize.tools.utils.format_response_as_csv",
    "ريليز_تولس_وتيلس_فورمات_لارج_ريسبونس_ويث_كسف_ترونكاتيون": "realize.tools.utils.format_large_response_with_csv_truncation",
    "ريليز_كلينت_ريليز_كلينت": "realize.client.RealizeClient",
    "ريليز_كلينت_ريليز_كلينت_احذف": "realize.client.RealizeClient.delete",
    "ريليز_كلينت_ريليز_كلينت_باتش": "realize.client.RealizeClient.patch",
    "ريليز_كلينت_ريليز_كلينت_بوت": "realize.client.RealizeClient.put",
    "ريليز_كلينت_ريليز_كلينت_بوست": "realize.client.RealizeClient.post",
    "ريليز_كلينت_ريليز_كلينت_جلب": "realize.client.RealizeClient.get",
    "ريليز_كلينت_ريليز_كلينت_ريكويست": "realize.client.RealizeClient.request",
    "ريليز_موديلس_توكين": "realize.models.Token",
}

REALIZE_MCP_CONSTS = {
}

IMPORT_MODULES = ['realize', 'realize.auth', 'realize.client', 'realize.config', 'realize.models', 'realize.tools.account_handlers', 'realize.tools.auth_handlers', 'realize.tools.campaign_handlers', 'realize.tools.registry', 'realize.tools.report_handlers', 'realize.tools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:realize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REALIZE_MCP_HELP = [
    "# realize_mcp - مكتبة realize للغة APL",
]

_REALIZE_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _realize_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REALIZE_MCP_CONSTS:
        return REALIZE_MCP_CONSTS[word]
    if word in REALIZE_MCP_FUNCS:
        return REALIZE_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REALIZE_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REALIZE_MCP_TOKEN.sub(_realize_mcp_replace, text)
