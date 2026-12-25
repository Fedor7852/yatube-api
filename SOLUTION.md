# Yatube API — выполненное задание

## Что реализовано

- Новое приложение `api`; вся логика API находится в нём.
- Аутентификация по токену DRF (`TokenAuthentication`). Все ресурсы API
  доступны только аутентифицированным пользователям.
- Токен выдаётся эндпоинтом `POST /api/v1/api-token-auth/`; в защищённых
  запросах он передаётся в заголовке `Authorization: Token <token>`.
- `posts` — полный CRUD через `ModelViewSet`. Автор назначается по токену
  и не может быть передан извне. Чужие посты можно читать, но нельзя
  изменять или удалять (403), даже администратору.
- `groups` — только чтение (`ReadOnlyModelViewSet`), попытки изменения
  возвращают 405.
- `comments` — CRUD только внутри адресуемого поста. Список и выборка
  комментария ограничены постом из URL; автор и пост только для чтения;
  изменять и удалять комментарий может только его автор (иначе 403).
- Валидация: пустой текст и несуществующая группа возвращают 400;
  несуществующие посты, группы и комментарии — 404.
- Ответы на POST/PUT/PATCH содержат сохранённый или изменённый объект
  с полями из ТЗ.

## Маршруты

| Метод(ы) | Маршрут |
|---|---|
| POST | `/api/v1/api-token-auth/` |
| GET, POST | `/api/v1/posts/` |
| GET, PUT, PATCH, DELETE | `/api/v1/posts/{post_id}/` |
| GET | `/api/v1/groups/` |
| GET | `/api/v1/groups/{group_id}/` |
| GET, POST | `/api/v1/posts/{post_id}/comments/` |
| GET, PUT, PATCH, DELETE | `/api/v1/posts/{post_id}/comments/{comment_id}/` |

## Структура решения

- `yatube_api/api/serializers.py` — `GroupSerializer`, `PostSerializer`,
  `CommentSerializer`.
- `yatube_api/api/views.py` — `PostViewSet`, `GroupViewSet`,
  `CommentViewSet`.
- `yatube_api/api/permissions.py` — `IsAuthorOrReadOnly`.
- `yatube_api/api/urls.py` — маршруты приложения `api`.
- `yatube_api/yatube_api/settings.py` — `rest_framework.authtoken`,
  `api.apps.ApiConfig`, настройки DRF.
- `yatube_api/yatube_api/urls.py` — подключение `api/v1/`.

## Запуск

Проверено на Python 3.9.25 и зависимостях из `requirements.txt`.

```powershell
# из корня проекта; подойдёт любой установленный Python 3.9
py -3.9 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

cd yatube_api
python manage.py migrate
python manage.py runserver
```

API будет доступно по адресу `http://127.0.0.1:8000/api/v1/`.

Для проверки коллекции Postman из Git Bash (каталог `postman_collection`):

```bash
bash set_up_data.sh
```

Скрипт создаёт тестовых пользователей и группу. Затем запустите сервер.
В каталоге `postman_collection` находятся две коллекции:

- `Yatube_API.postman_collection.json` — авторская коллекция для проверки
  API по ТЗ: аутентификация, группы, CRUD постов и комментариев, права
  доступа, валидация и автоматическая очистка созданных данных;
- `CRUD_for_yatube.postman_collection.json` — исходная коллекция для
  отладки, приложенная к заданию.

Коллекции можно запустить в Postman через Collection Runner или официальным
CLI Postman — Newman:

```bash
newman run postman_collection/Yatube_API.postman_collection.json
```

## Результаты проверки

- `pytest` (Python 3.9.25, pytest 6.2.4, pytest-django 4.4.0):
  **49 passed, 0 failed**.
- `flake8 .` (flake8 7.3.0, конфигурация проекта `setup.cfg`):
  **0 нарушений**.
- `python manage.py check`: ошибок нет.
- `python manage.py makemigrations --check --dry-run`: изменений моделей нет.
- Авторская коллекция `Yatube_API.postman_collection.json` в Newman 6.2.3:
  **45 из 45 запросов успешно**, **80 из 80 проверок (assertions) успешно**,
  0 ошибок. Повторный запуск без очистки БД также проходит полностью.
- Исходная коллекция из задания в Newman 6.2.3: **60 из 60 запросов
  успешно**, **88 из 88 проверок (assertions) успешно**, 0 ошибок.
