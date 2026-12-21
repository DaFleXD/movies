# Тесты фильмов

Проверки API Cinescope для `/movies`. Нужен Python 3.11 или новее.

## Запуск

Установите зависимости и запустите тесты без авторизации.

```sh
python -m pip install -r requirements.txt
python -m pytest -m public
```

Для всех тестов скопируйте `.env.example` в `.env`.
Укажите почту и пароль учебного аккаунта с ролью `SUPER_ADMIN`.

```sh
python -m pytest -v
```

Тесты сами создают и удаляют свои фильмы.
