# devops-ci-app

Учебное приложение для дисциплины «Инструменты DevOps».
CI/CD: GitHub Actions + Ansible, деплой на VM через self-hosted runner.

## Структура

- `app/` — исходный код приложения (версия в `app/app.py`)
- `tests/` — тесты (версия в `tests/test_app.py`)
- `ansible/` — плейбук и роли для деплоя на VM
- `.github/workflows/ci.yml` — конвейер: lint → test → image → deploy

## Конвейер

- `lint`, `test`, `image` — выполняются на GitHub-hosted runner
- `deploy` — только для push в `main`, на self-hosted runner с меткой `devops-vm`
- SHA коммита передаётся в Ansible через `-e app_tag=$GITHUB_SHA`, `group_vars/all.yml` не изменяется

## Запуск

Приложение разворачивается автоматически после merge в `main`.
Проверка: `curl http://<IP>/health`
