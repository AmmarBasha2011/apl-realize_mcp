Last updated: 2026-12-08

# مكتبة realize_mcp للغة APL

مكتبة realize للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `realize`.

## التثبيت

```
عمار مكتبة تحميل realize_mcp
```

أو من داخل مشروعك:

```apl
استورد realize
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `realize`، فلازم تكون متسطبة:

```
pip install realize-mcp
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 34، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريليز_إعداد_إعداد` | `realize.config.Config` | دالة |
| `ريليز_إعداد_إعداد_فاليدات_كلينت_سيكريت` | `realize.config.Config.validate_client_secret` | دالة |
| `ريليز_إعداد_إعداد_فاليدات_كلينت_يد` | `realize.config.Config.validate_client_id` | دالة |
| `ريليز_اوث_ريليز_اوث` | `realize.auth.RealizeAuth` | دالة |
| `ريليز_اوث_ريليز_اوث_جلب_اوث_توكين` | `realize.auth.RealizeAuth.get_auth_token` | دالة |
| `ريليز_اوث_ريليز_اوث_جلب_اوث_هيدير` | `realize.auth.RealizeAuth.get_auth_header` | دالة |
| `ريليز_اوث_ريليز_اوث_جلب_توكين_ديتيلس` | `realize.auth.RealizeAuth.get_token_details` | دالة |
| `ريليز_تولس_اكاونت_هاندليرس_سيرتش_اكاونتس` | `realize.tools.account_handlers.search_accounts` | دالة |
| `ريليز_تولس_اوث_هاندليرس_جلب_اوث_توكين` | `realize.tools.auth_handlers.get_auth_token` | دالة |
| `ريليز_تولس_اوث_هاندليرس_جلب_توكين_ديتيلس` | `realize.tools.auth_handlers.get_token_details` | دالة |
| `ريليز_تولس_ريبورت_هاندليرس_جلب_توب_كامبيجن_كونتينت_ريبورت` | `realize.tools.report_handlers.get_top_campaign_content_report` | دالة |
| `ريليز_تولس_ريبورت_هاندليرس_جلب_كامبيجن_بريكدون_ريبورت` | `realize.tools.report_handlers.get_campaign_breakdown_report` | دالة |
| `ريليز_تولس_ريبورت_هاندليرس_جلب_كامبيجن_سيت_يوم_بريكدون_ريبورت` | `realize.tools.report_handlers.get_campaign_site_day_breakdown_report` | دالة |
| `ريليز_تولس_ريبورت_هاندليرس_جلب_كامبيجن_هيستوري_ريبورت` | `realize.tools.report_handlers.get_campaign_history_report` | دالة |
| `ريليز_تولس_ريجيستري_جلب_تول_كاتيجوريس` | `realize.tools.registry.get_tool_categories` | دالة |
| `ريليز_تولس_ريجيستري_جلب_تولس_حسب_كاتيجوري` | `realize.tools.registry.get_tools_by_category` | دالة |
| `ريليز_تولس_ريجيستري_جلب_كل_تولس` | `realize.tools.registry.get_all_tools` | دالة |
| `ريليز_تولس_كامبيجن_هاندليرس_جلب_كامبيجن` | `realize.tools.campaign_handlers.get_campaign` | دالة |
| `ريليز_تولس_كامبيجن_هاندليرس_جلب_كامبيجن_عناصر` | `realize.tools.campaign_handlers.get_campaign_items` | دالة |
| `ريليز_تولس_كامبيجن_هاندليرس_جلب_كامبيجن_عنصر` | `realize.tools.campaign_handlers.get_campaign_item` | دالة |
| `ريليز_تولس_كامبيجن_هاندليرس_جلب_كل_كامبيجنس` | `realize.tools.campaign_handlers.get_all_campaigns` | دالة |
| `ريليز_تولس_وتيلس_ساف_جلب` | `realize.tools.utils.safe_get` | دالة |
| `ريليز_تولس_وتيلس_فاليدات_اكاونت_يد` | `realize.tools.utils.validate_account_id` | دالة |
| `ريليز_تولس_وتيلس_فورمات_ريسبونس` | `realize.tools.utils.format_response` | دالة |
| `ريليز_تولس_وتيلس_فورمات_ريسبونس_اس_كسف` | `realize.tools.utils.format_response_as_csv` | دالة |
| `ريليز_تولس_وتيلس_فورمات_لارج_ريسبونس_ويث_كسف_ترونكاتيون` | `realize.tools.utils.format_large_response_with_csv_truncation` | دالة |
| `ريليز_كلينت_ريليز_كلينت` | `realize.client.RealizeClient` | دالة |
| `ريليز_كلينت_ريليز_كلينت_احذف` | `realize.client.RealizeClient.delete` | دالة |
| `ريليز_كلينت_ريليز_كلينت_باتش` | `realize.client.RealizeClient.patch` | دالة |
| `ريليز_كلينت_ريليز_كلينت_بوت` | `realize.client.RealizeClient.put` | دالة |
| `ريليز_كلينت_ريليز_كلينت_بوست` | `realize.client.RealizeClient.post` | دالة |
| `ريليز_كلينت_ريليز_كلينت_جلب` | `realize.client.RealizeClient.get` | دالة |
| `ريليز_كلينت_ريليز_كلينت_ريكويست` | `realize.client.RealizeClient.request` | دالة |
| `ريليز_موديلس_توكين` | `realize.models.Token` | دالة |
