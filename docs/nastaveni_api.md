# Nastavení YouTube API (jednorázově, ~15 min)

Agent Honzu provede krok za krokem. Nic z toho se neukládá do Gitu.

1. https://console.cloud.google.com → přihlásit se účtem, který spravuje kanál → **Nový projekt** „ucebna12“.
2. **APIs & Services → Library**: zapnout **YouTube Data API v3** a **YouTube Analytics API**.
3. **OAuth consent screen**: typ *External*, název „Učebna studio“, e-mail Honzy; v *Test users* přidat Honzův e-mail.
   (Aplikace zůstane v testovacím režimu – stačí to; token je nutné obnovit jednou za 7 dní přihlášením v prohlížeči.)
4. **Credentials → Create credentials → OAuth client ID → Desktop app** → stáhnout JSON.
5. Uložit jako `%USERPROFILE%\.ucebna\client_secret.json`.
6. `.venv\Scripts\python -m ucebna.analytika snimek` → otevře se prohlížeč, povolit přístup (jen čtení).

Pozn.: CTR a zobrazení náhledů API neposkytuje – ty se berou ze Studia (screenshot/export).
