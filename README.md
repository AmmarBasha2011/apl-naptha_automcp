Last updated: 2026-12-08

# مكتبة naptha_automcp للغة APL

مكتبة automcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `automcp`.

## التثبيت

```
عمار مكتبة تحميل naptha_automcp
```

أو من داخل مشروعك:

```apl
استورد automcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `automcp`، فلازم تكون متسطبة:

```
pip install naptha-automcp
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتومكب_ادابتيرس_بيدانتيك_إنشاء_بيدانتيك_ادابتير` | `automcp.adapters.pydantic.create_pydantic_adapter` | دالة |
| `اوتومكب_ادابتيرس_كريوي_إنشاء_كريوي_ادابتير` | `automcp.adapters.crewai.create_crewai_adapter` | دالة |
| `اوتومكب_ادابتيرس_لانجراف_إنشاء_لانجراف_ادابتير` | `automcp.adapters.langgraph.create_langgraph_adapter` | دالة |
| `اوتومكب_ادابتيرس_مكب_اجينت_إنشاء_مكب_اجينت_ادابتير` | `automcp.adapters.mcp_agent.create_mcp_agent_adapter` | دالة |
| `اوتومكب_ادابتيرس_وتيلس_ينسور_سيرياليزابل` | `automcp.adapters.utils.ensure_serializable` | دالة |
| `اوتومكب_كلي_إنشاء_مكب_سيرفير_ملف` | `automcp.cli.create_mcp_server_file` | دالة |
| `اوتومكب_كلي_حمّل_افيلابل_فراميوركس` | `automcp.cli.load_available_frameworks` | دالة |
| `اوتومكب_كلي_سيرف_كوماند` | `automcp.cli.serve_command` | دالة |
| `اوتومكب_كلي_مين` | `automcp.cli.main` | دالة |
| `اوتومكب_كلي_ينيت_كوماند` | `automcp.cli.init_command` | دالة |
