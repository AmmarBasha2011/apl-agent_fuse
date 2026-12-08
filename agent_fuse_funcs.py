"""مولّد تلقائياً — مكتبة agent_fuse لـ APL.

مكتبة agent_fuse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agent_fuse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENT_FUSE_FUNCS = {
    "اجينت_فوس_إعداد_اجينت_فوس_سيتينجس": "agent_fuse.config.AgentFuseSettings",
    "اجينت_فوس_إعداد_اجينت_فوس_سيتينجس_يكسباند_دب_مسار": "agent_fuse.config.AgentFuseSettings.expand_db_path",
    "اجينت_فوس_إعداد_اجينت_فوس_سيتينجس_ينسور_دب_ديريكتوري": "agent_fuse.config.AgentFuseSettings.ensure_db_directory",
    "اجينت_فوس_إعداد_جلب_سيتينجس": "agent_fuse.config.get_settings",
    "اجينت_فوس_إعداد_ريسيت_سيتينجس": "agent_fuse.config.reset_settings",
    "اجينت_فوس_إعداد_كونفيجور": "agent_fuse.config.configure",
    "اجينت_فوس_بر_فليغت": "agent_fuse.pre_flight",
    "اجينت_فوس_بوست_فليغت": "agent_fuse.post_flight",
    "اجينت_فوس_جوارد": "agent_fuse.guard",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB": "agent_fuse.storage.sqlite.AgentFuseDB",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_أغلق": "agent_fuse.storage.sqlite.AgentFuseDB.close",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_ترانساكتيون": "agent_fuse.storage.sqlite.AgentFuseDB.transaction",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_جلب_إجمالي_سبيند": "agent_fuse.storage.sqlite.AgentFuseDB.get_total_spend",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_جلب_وساج_إحصاءات": "agent_fuse.storage.sqlite.AgentFuseDB.get_usage_stats",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_سجل_وساج": "agent_fuse.storage.sqlite.AgentFuseDB.log_usage",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_كونيكتيون": "agent_fuse.storage.sqlite.AgentFuseDB.connection",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_يكسيكوت_ويث_إعادة_محاولة": "agent_fuse.storage.sqlite.AgentFuseDB.execute_with_retry",
    "اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_ينيتياليز": "agent_fuse.storage.sqlite.AgentFuseDB.initialize",
    "اجينت_فوس_ستوراج_سقليت_جلب_دب": "agent_fuse.storage.sqlite.get_db",
    "اجينت_فوس_ستوراج_سقليت_ريسيت_دب": "agent_fuse.storage.sqlite.reset_db",
    "اجينت_فوس_كور_حالة_ماناجير_جلب_حالة_ماناجير": "agent_fuse.core.state_manager.get_state_manager",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير": "agent_fuse.core.state_manager.StateManager",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_أضف_وساج": "agent_fuse.core.state_manager.StateManager.add_usage",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_تشيك_بودجيت": "agent_fuse.core.state_manager.StateManager.check_budget",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_إجمالي_سبيند": "agent_fuse.core.state_manager.StateManager.get_total_spend",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_إحصاءات": "agent_fuse.core.state_manager.StateManager.get_stats",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_سيسيون_سبيند": "agent_fuse.core.state_manager.StateManager.get_session_spend",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_كورينت_سبيند": "agent_fuse.core.state_manager.StateManager.get_current_spend",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_ينستانك": "agent_fuse.core.state_manager.StateManager.get_instance",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_ريسيت_سيسيون": "agent_fuse.core.state_manager.StateManager.reset_session",
    "اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_ريسيت_ينستانك": "agent_fuse.core.state_manager.StateManager.reset_instance",
    "اجينت_فوس_كور_حالة_ماناجير_سيسيون_حالة": "agent_fuse.core.state_manager.SessionState",
    "اجينت_فوس_كور_حالة_ماناجير_وساج_إحصاءات": "agent_fuse.core.state_manager.UsageStats",
    "اجينت_فوس_كور_سيركويت_بريكير_بر_فليغت": "agent_fuse.core.circuit_breaker.pre_flight",
    "اجينت_فوس_كور_سيركويت_بريكير_بوست_فليغت": "agent_fuse.core.circuit_breaker.post_flight",
    "اجينت_فوس_كور_سيركويت_بريكير_جلب_سيركويت_بريكير": "agent_fuse.core.circuit_breaker.get_circuit_breaker",
    "اجينت_فوس_كور_سيركويت_بريكير_جوارد": "agent_fuse.core.circuit_breaker.guard",
    "اجينت_فوس_كور_سيركويت_بريكير_ريسيت_سيركويت_بريكير": "agent_fuse.core.circuit_breaker.reset_circuit_breaker",
    "اجينت_فوس_كور_سيركويت_بريكير_سيركويت_بريكير": "agent_fuse.core.circuit_breaker.CircuitBreaker",
    "اجينت_فوس_كور_سيركويت_بريكير_سيركويت_بريكير_بر_فليغت": "agent_fuse.core.circuit_breaker.CircuitBreaker.pre_flight",
    "اجينت_فوس_كور_سيركويت_بريكير_سيركويت_بريكير_بوست_فليغت": "agent_fuse.core.circuit_breaker.CircuitBreaker.post_flight",
    "اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري": "agent_fuse.core.cost_tracker.PricingRegistry",
    "اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري_جلب_بريسينج": "agent_fuse.core.cost_tracker.PricingRegistry.get_pricing",
    "اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري_جلب_ينستانك": "agent_fuse.core.cost_tracker.PricingRegistry.get_instance",
    "اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري_ريسيت": "agent_fuse.core.cost_tracker.PricingRegistry.reset",
    "اجينت_فوس_كور_كوست_تراكير_جلب_موديل_بريسينج": "agent_fuse.core.cost_tracker.get_model_pricing",
    "اجينت_فوس_كور_كوست_تراكير_ريلود_بريسينج": "agent_fuse.core.cost_tracker.reload_pricing",
    "اجينت_فوس_كور_كوست_تراكير_فورمات_كوست": "agent_fuse.core.cost_tracker.format_cost",
    "اجينت_فوس_كور_كوست_تراكير_كالكولات_كوست": "agent_fuse.core.cost_tracker.calculate_cost",
    "اجينت_فوس_كور_كوست_تراكير_موديل_بريسينج": "agent_fuse.core.cost_tracker.ModelPricing",
    "اجينت_فوس_كور_كوست_تراكير_يستيمات_كوست": "agent_fuse.core.cost_tracker.estimate_cost",
    "اجينت_فوس_كور_لوب_ديتيكتور_تشيك_لوب": "agent_fuse.core.loop_detector.check_loop",
    "اجينت_فوس_كور_لوب_ديتيكتور_جلب_لوب_ديتيكتور": "agent_fuse.core.loop_detector.get_loop_detector",
    "اجينت_فوس_كور_لوب_ديتيكتور_ريسيت_لوب_ديتيكتور": "agent_fuse.core.loop_detector.reset_loop_detector",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور": "agent_fuse.core.loop_detector.LoopDetector",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_تشيك": "agent_fuse.core.loop_detector.LoopDetector.check",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_جلب_كاونتس": "agent_fuse.core.loop_detector.LoopDetector.get_counts",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_جلب_ينستانك": "agent_fuse.core.loop_detector.LoopDetector.get_instance",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_ريسيت_سيسيون": "agent_fuse.core.loop_detector.LoopDetector.reset_session",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_ريسيت_كل": "agent_fuse.core.loop_detector.LoopDetector.reset_all",
    "اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_ريسيت_ينستانك": "agent_fuse.core.loop_detector.LoopDetector.reset_instance",
    "اجينت_فوس_كور_يكسيبتيونس_سينتينيل_بودجيت_يكسيديد": "agent_fuse.core.exceptions.SentinelBudgetExceeded",
    "اجينت_فوس_كور_يكسيبتيونس_سينتينيل_خطأ": "agent_fuse.core.exceptions.SentinelError",
    "اجينت_فوس_كور_يكسيبتيونس_سينتينيل_سيستيم_خطأ": "agent_fuse.core.exceptions.SentinelSystemError",
    "اجينت_فوس_كور_يكسيبتيونس_سينتينيل_لوب_خطأ": "agent_fuse.core.exceptions.SentinelLoopError",
    "اجينت_فوس_لوب_جوارد": "agent_fuse.loop_guard",
    "اجينت_فوس_مونيتور": "agent_fuse.monitor",
    "اجينت_فوس_وتيلس_توكين_هيوريستيكس_هل_تيكتوكين_افيلابل": "agent_fuse.utils.token_heuristics.is_tiktoken_available",
    "اجينت_فوس_وتيلس_توكين_هيوريستيكس_يستيمات_توكينس": "agent_fuse.utils.token_heuristics.estimate_tokens",
    "اجينت_فوس_وتيلس_توكين_هيوريستيكس_يستيمات_ميساجيس_توكينس": "agent_fuse.utils.token_heuristics.estimate_messages_tokens",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_إعادة_محاولة": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_retry",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_تول_بدء": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_tool_start",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_تول_خطأ": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_tool_error",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_تول_نهاية": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_tool_end",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_سلسلة_بدء": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_chain_start",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_سلسلة_خطأ": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_chain_error",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_سلسلة_نهاية": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_chain_end",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_لم_بدء": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_llm_start",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_لم_خطأ": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_llm_error",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_لم_نهاية": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_llm_end",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_نص": "agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_text",
    "اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_افتح_AI": "agent_fuse.integrations.openai_shim.AgentFuseOpenAI",
    "اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_تشات": "agent_fuse.integrations.openai_shim.AgentFuseChat",
    "اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_كومبليتيونس": "agent_fuse.integrations.openai_shim.AgentFuseCompletions",
    "اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_كومبليتيونس_إنشاء": "agent_fuse.integrations.openai_shim.AgentFuseCompletions.create",
    "اجينت_فوس_ينيت": "agent_fuse.init",
}

AGENT_FUSE_CONSTS = {
    "اجينت_فوس_ستوراج_سقليت_TYPE_تشيكينج": "agent_fuse.storage.sqlite.TYPE_CHECKING",
    "اجينت_فوس_كور_حالة_ماناجير_TYPE_تشيكينج": "agent_fuse.core.state_manager.TYPE_CHECKING",
    "اجينت_فوس_كور_سيركويت_بريكير_TYPE_تشيكينج": "agent_fuse.core.circuit_breaker.TYPE_CHECKING",
    "اجينت_فوس_كور_لوب_ديتيكتور_TYPE_تشيكينج": "agent_fuse.core.loop_detector.TYPE_CHECKING",
    "اجينت_فوس_كور_يكسيبتيونس_TYPE_تشيكينج": "agent_fuse.core.exceptions.TYPE_CHECKING",
    "اجينت_فوس_وتيلس_توكين_هيوريستيكس_TYPE_تشيكينج": "agent_fuse.utils.token_heuristics.TYPE_CHECKING",
    "اجينت_فوس_ينتيجراتيونس_لانجتشين_TYPE_تشيكينج": "agent_fuse.integrations.langchain.TYPE_CHECKING",
    "اجينت_فوس_ينتيجراتيونس_وبيني_شيم_TYPE_تشيكينج": "agent_fuse.integrations.openai_shim.TYPE_CHECKING",
}

IMPORT_MODULES = ['agent_fuse', 'agent_fuse.config', 'agent_fuse.core.circuit_breaker', 'agent_fuse.core.cost_tracker', 'agent_fuse.core.exceptions', 'agent_fuse.core.loop_detector', 'agent_fuse.core.state_manager', 'agent_fuse.integrations.langchain', 'agent_fuse.integrations.openai_shim', 'agent_fuse.storage.sqlite', 'agent_fuse.utils.token_heuristics']
IMPORT_CHECK = r"(?<![\w.])(?:agent_fuse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENT_FUSE_HELP = [
    "# agent_fuse - مكتبة agent_fuse للغة APL",
]

_AGENT_FUSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agent_fuse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENT_FUSE_CONSTS:
        return AGENT_FUSE_CONSTS[word]
    if word in AGENT_FUSE_FUNCS:
        return AGENT_FUSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENT_FUSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENT_FUSE_TOKEN.sub(_agent_fuse_replace, text)
