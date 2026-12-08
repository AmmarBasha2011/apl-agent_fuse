# مكتبة agent_fuse للغة APL

مكتبة agent_fuse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agent_fuse`.

## التثبيت

```
عمار مكتبة تحميل agent_fuse
```

أو من داخل مشروعك:

```apl
استورد agent_fuse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agent_fuse`، فلازم تكون متسطبة:

```
pip install agent-fuse
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 87، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينت_فوس_إعداد_اجينت_فوس_سيتينجس` | `agent_fuse.config.AgentFuseSettings` | دالة |
| `اجينت_فوس_إعداد_اجينت_فوس_سيتينجس_يكسباند_دب_مسار` | `agent_fuse.config.AgentFuseSettings.expand_db_path` | دالة |
| `اجينت_فوس_إعداد_اجينت_فوس_سيتينجس_ينسور_دب_ديريكتوري` | `agent_fuse.config.AgentFuseSettings.ensure_db_directory` | دالة |
| `اجينت_فوس_إعداد_جلب_سيتينجس` | `agent_fuse.config.get_settings` | دالة |
| `اجينت_فوس_إعداد_ريسيت_سيتينجس` | `agent_fuse.config.reset_settings` | دالة |
| `اجينت_فوس_إعداد_كونفيجور` | `agent_fuse.config.configure` | دالة |
| `اجينت_فوس_بر_فليغت` | `agent_fuse.pre_flight` | دالة |
| `اجينت_فوس_بوست_فليغت` | `agent_fuse.post_flight` | دالة |
| `اجينت_فوس_جوارد` | `agent_fuse.guard` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB` | `agent_fuse.storage.sqlite.AgentFuseDB` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_أغلق` | `agent_fuse.storage.sqlite.AgentFuseDB.close` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_ترانساكتيون` | `agent_fuse.storage.sqlite.AgentFuseDB.transaction` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_جلب_إجمالي_سبيند` | `agent_fuse.storage.sqlite.AgentFuseDB.get_total_spend` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_جلب_وساج_إحصاءات` | `agent_fuse.storage.sqlite.AgentFuseDB.get_usage_stats` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_سجل_وساج` | `agent_fuse.storage.sqlite.AgentFuseDB.log_usage` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_كونيكتيون` | `agent_fuse.storage.sqlite.AgentFuseDB.connection` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_يكسيكوت_ويث_إعادة_محاولة` | `agent_fuse.storage.sqlite.AgentFuseDB.execute_with_retry` | دالة |
| `اجينت_فوس_ستوراج_سقليت_اجينت_فوس_DB_ينيتياليز` | `agent_fuse.storage.sqlite.AgentFuseDB.initialize` | دالة |
| `اجينت_فوس_ستوراج_سقليت_جلب_دب` | `agent_fuse.storage.sqlite.get_db` | دالة |
| `اجينت_فوس_ستوراج_سقليت_ريسيت_دب` | `agent_fuse.storage.sqlite.reset_db` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_جلب_حالة_ماناجير` | `agent_fuse.core.state_manager.get_state_manager` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير` | `agent_fuse.core.state_manager.StateManager` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_أضف_وساج` | `agent_fuse.core.state_manager.StateManager.add_usage` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_تشيك_بودجيت` | `agent_fuse.core.state_manager.StateManager.check_budget` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_إجمالي_سبيند` | `agent_fuse.core.state_manager.StateManager.get_total_spend` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_إحصاءات` | `agent_fuse.core.state_manager.StateManager.get_stats` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_سيسيون_سبيند` | `agent_fuse.core.state_manager.StateManager.get_session_spend` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_كورينت_سبيند` | `agent_fuse.core.state_manager.StateManager.get_current_spend` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_جلب_ينستانك` | `agent_fuse.core.state_manager.StateManager.get_instance` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_ريسيت_سيسيون` | `agent_fuse.core.state_manager.StateManager.reset_session` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_حالة_ماناجير_ريسيت_ينستانك` | `agent_fuse.core.state_manager.StateManager.reset_instance` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_سيسيون_حالة` | `agent_fuse.core.state_manager.SessionState` | دالة |
| `اجينت_فوس_كور_حالة_ماناجير_وساج_إحصاءات` | `agent_fuse.core.state_manager.UsageStats` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_بر_فليغت` | `agent_fuse.core.circuit_breaker.pre_flight` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_بوست_فليغت` | `agent_fuse.core.circuit_breaker.post_flight` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_جلب_سيركويت_بريكير` | `agent_fuse.core.circuit_breaker.get_circuit_breaker` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_جوارد` | `agent_fuse.core.circuit_breaker.guard` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_ريسيت_سيركويت_بريكير` | `agent_fuse.core.circuit_breaker.reset_circuit_breaker` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_سيركويت_بريكير` | `agent_fuse.core.circuit_breaker.CircuitBreaker` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_سيركويت_بريكير_بر_فليغت` | `agent_fuse.core.circuit_breaker.CircuitBreaker.pre_flight` | دالة |
| `اجينت_فوس_كور_سيركويت_بريكير_سيركويت_بريكير_بوست_فليغت` | `agent_fuse.core.circuit_breaker.CircuitBreaker.post_flight` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري` | `agent_fuse.core.cost_tracker.PricingRegistry` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري_جلب_بريسينج` | `agent_fuse.core.cost_tracker.PricingRegistry.get_pricing` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري_جلب_ينستانك` | `agent_fuse.core.cost_tracker.PricingRegistry.get_instance` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_بريسينج_ريجيستري_ريسيت` | `agent_fuse.core.cost_tracker.PricingRegistry.reset` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_جلب_موديل_بريسينج` | `agent_fuse.core.cost_tracker.get_model_pricing` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_ريلود_بريسينج` | `agent_fuse.core.cost_tracker.reload_pricing` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_فورمات_كوست` | `agent_fuse.core.cost_tracker.format_cost` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_كالكولات_كوست` | `agent_fuse.core.cost_tracker.calculate_cost` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_موديل_بريسينج` | `agent_fuse.core.cost_tracker.ModelPricing` | دالة |
| `اجينت_فوس_كور_كوست_تراكير_يستيمات_كوست` | `agent_fuse.core.cost_tracker.estimate_cost` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_تشيك_لوب` | `agent_fuse.core.loop_detector.check_loop` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_جلب_لوب_ديتيكتور` | `agent_fuse.core.loop_detector.get_loop_detector` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_ريسيت_لوب_ديتيكتور` | `agent_fuse.core.loop_detector.reset_loop_detector` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور` | `agent_fuse.core.loop_detector.LoopDetector` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_تشيك` | `agent_fuse.core.loop_detector.LoopDetector.check` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_جلب_كاونتس` | `agent_fuse.core.loop_detector.LoopDetector.get_counts` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_جلب_ينستانك` | `agent_fuse.core.loop_detector.LoopDetector.get_instance` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_ريسيت_سيسيون` | `agent_fuse.core.loop_detector.LoopDetector.reset_session` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_ريسيت_كل` | `agent_fuse.core.loop_detector.LoopDetector.reset_all` | دالة |
| `اجينت_فوس_كور_لوب_ديتيكتور_لوب_ديتيكتور_ريسيت_ينستانك` | `agent_fuse.core.loop_detector.LoopDetector.reset_instance` | دالة |
| `اجينت_فوس_كور_يكسيبتيونس_سينتينيل_بودجيت_يكسيديد` | `agent_fuse.core.exceptions.SentinelBudgetExceeded` | دالة |
| `اجينت_فوس_كور_يكسيبتيونس_سينتينيل_خطأ` | `agent_fuse.core.exceptions.SentinelError` | دالة |
| `اجينت_فوس_كور_يكسيبتيونس_سينتينيل_سيستيم_خطأ` | `agent_fuse.core.exceptions.SentinelSystemError` | دالة |
| `اجينت_فوس_كور_يكسيبتيونس_سينتينيل_لوب_خطأ` | `agent_fuse.core.exceptions.SentinelLoopError` | دالة |
| `اجينت_فوس_لوب_جوارد` | `agent_fuse.loop_guard` | دالة |
| `اجينت_فوس_مونيتور` | `agent_fuse.monitor` | دالة |
| `اجينت_فوس_وتيلس_توكين_هيوريستيكس_هل_تيكتوكين_افيلابل` | `agent_fuse.utils.token_heuristics.is_tiktoken_available` | دالة |
| `اجينت_فوس_وتيلس_توكين_هيوريستيكس_يستيمات_توكينس` | `agent_fuse.utils.token_heuristics.estimate_tokens` | دالة |
| `اجينت_فوس_وتيلس_توكين_هيوريستيكس_يستيمات_ميساجيس_توكينس` | `agent_fuse.utils.token_heuristics.estimate_messages_tokens` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_إعادة_محاولة` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_retry` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_تول_بدء` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_tool_start` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_تول_خطأ` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_tool_error` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_تول_نهاية` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_tool_end` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_سلسلة_بدء` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_chain_start` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_سلسلة_خطأ` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_chain_error` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_سلسلة_نهاية` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_chain_end` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_لم_بدء` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_llm_start` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_لم_خطأ` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_llm_error` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_لم_نهاية` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_llm_end` | دالة |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_اجينت_فوس_رد_نداء_هاندلير_عند_نص` | `agent_fuse.integrations.langchain.AgentFuseCallbackHandler.on_text` | دالة |
| `اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_افتح_AI` | `agent_fuse.integrations.openai_shim.AgentFuseOpenAI` | دالة |
| `اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_تشات` | `agent_fuse.integrations.openai_shim.AgentFuseChat` | دالة |
| `اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_كومبليتيونس` | `agent_fuse.integrations.openai_shim.AgentFuseCompletions` | دالة |
| `اجينت_فوس_ينتيجراتيونس_وبيني_شيم_اجينت_فوس_كومبليتيونس_إنشاء` | `agent_fuse.integrations.openai_shim.AgentFuseCompletions.create` | دالة |
| `اجينت_فوس_ينيت` | `agent_fuse.init` | دالة |
| `اجينت_فوس_ستوراج_سقليت_TYPE_تشيكينج` | `agent_fuse.storage.sqlite.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_كور_حالة_ماناجير_TYPE_تشيكينج` | `agent_fuse.core.state_manager.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_كور_سيركويت_بريكير_TYPE_تشيكينج` | `agent_fuse.core.circuit_breaker.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_كور_لوب_ديتيكتور_TYPE_تشيكينج` | `agent_fuse.core.loop_detector.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_كور_يكسيبتيونس_TYPE_تشيكينج` | `agent_fuse.core.exceptions.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_وتيلس_توكين_هيوريستيكس_TYPE_تشيكينج` | `agent_fuse.utils.token_heuristics.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_ينتيجراتيونس_لانجتشين_TYPE_تشيكينج` | `agent_fuse.integrations.langchain.TYPE_CHECKING` | ثابت |
| `اجينت_فوس_ينتيجراتيونس_وبيني_شيم_TYPE_تشيكينج` | `agent_fuse.integrations.openai_shim.TYPE_CHECKING` | ثابت |
