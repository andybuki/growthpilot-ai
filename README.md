# GrowthPilot AI

Полуавтономный маркетинговый агент для небольших приложений и сайтов.
Пилотный продукт: **FileLens** (`products/filelens.yaml`).

## Принцип

- Агенты сами исследуют, анализируют и пишут черновики.
- Всё, что публикуется или отправляется людям, идёт только после одобрения владельца.
- Один продукт = один YAML-файл в `products/`. Агенты общие.

## Структура

```
products/        профили продуктов (факты, аудитория, конкуренты, правила)
prompts/         инструкции для агентов
growthpilot/     код (llm.py — вызов Claude API, agents/ — агенты)
reports/         отчёты агентов, по папке на продукт
.github/workflows/  запуск по кнопке или по расписанию
```

## Запуск локально

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...   # ключ из console.anthropic.com
python -m growthpilot research filelens
```

## Запуск в GitHub Actions

1. Settings → Secrets and variables → Actions → `ANTHROPIC_API_KEY`.
2. Actions → "Research agent" → Run workflow.
3. Отчёт появится в `reports/filelens/`.

## Дорожная карта

1. [x] Каркас и профиль FileLens
2. [ ] Агент-исследователь (конкуренты, ключевые слова, площадки, обсуждения)
3. [ ] Telegram-бот: отчёты и кнопки «одобрить / отклонить»
4. [ ] Контент-агент: статьи и посты
5. [ ] Расписание и аналитика
6. [ ] Остальные продукты
