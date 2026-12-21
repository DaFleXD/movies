import logging

from requests import Response, Session

logger = logging.getLogger(__name__)


class CustomRequester:
    """Отправляет запрос и проверяет статус."""

    def __init__(self, session: Session, base_url: str):
        self.session = session
        self.base_url = base_url.rstrip("/")
        self.session.headers.update({"Accept": "application/json"})

    def _update_session_headers(self, headers: dict) -> None:
        self.session.headers.update(headers)

    def send_request(
        self,
        method: str,
        endpoint: str,
        *,
        data: dict | None = None,
        params: dict | None = None,
        expected_status: int | tuple[int, ...] = 200,
        **kwargs,
    ) -> Response:
        kwargs.setdefault("timeout", (5, 15))
        response = self.session.request(
            method,
            f"{self.base_url}/{endpoint.lstrip('/')}",
            json=data,
            params=params,
            **kwargs,
        )
        # Пароль и токен в лог не пишем.
        logger.info(
            "%s %s → %s (%.0f мс)",
            method,
            response.url,
            response.status_code,
            response.elapsed.total_seconds() * 1000,
        )
        allowed = (
            (expected_status,) if isinstance(expected_status, int) else expected_status
        )
        if response.status_code not in allowed:
            raise AssertionError(
                f"{method} {response.url}: ожидался HTTP {expected_status}, "
                f"получен {response.status_code} {response.reason}"
            )
        return response
