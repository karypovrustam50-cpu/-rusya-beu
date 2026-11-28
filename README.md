# RUSYA BEU backend — үлгү

Бул сервер өз алдынча тиркеме үчүн лицензия/активациянын баштапкы үлгүсү.
Free Fire'га кошулбайт жана оюнга кийлигишпейт.

## Маанилүү
- Бул — демо деңгээлдеги код; өндүрүшкө чыгардан мурда HTTPS, күчтүү сырсөздөр,
  rate limiting, журналдоо, backup жана маалымат базасын коргоо керек.
- `ADMIN_API_SECRET` сөзсүз күчтүү кокустук мааниге алмаштырылсын.
- BOT_TOKEN жана башка сырларды эч качан тиркемеге же GitHub'га жазбаңыз.
- Бир код биринчи жолу активдешкенде мөөнөт башталат; ошол эле түзмөк эмес, коддун өзүнүн мөөнөтү текшерилет.
- Telegram боттун `requests` көз карандылыгы үчүн `pip install -r requirements.txt` жетиштүү.

## Сервер чөйрө өзгөрмөлөрү
`ADMIN_API_SECRET`, `DATABASE_PATH`

## Бот чөйрө өзгөрмөлөрү
`BOT_TOKEN`, `ADMIN_TELEGRAM_ID`, `API_URL`, `ADMIN_API_SECRET`

## Эндпоинттер
- `GET /health`
- `POST /activate` JSON: `{"code":"RUSYA-..."}`
- `POST /admin/create-key` header `X-Admin-Secret`, JSON: `{"days":7}`
- `GET /admin/keys` header `X-Admin-Secret`

Бул баштапкы үлгүдө Telegram бот кодду чыгарат. Аны коомдук серверге чыгаруудан мурда
администратор сырын жана HTTPS конфигурациясын тууралаңыз.
