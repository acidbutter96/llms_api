import logging
from pathlib import Path
from urllib.parse import urlparse
from .environments import env


class _ColoredFormatter(logging.Formatter):
    TEMPLATE = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    LEVEL_COLORS = {
            "DEBUG": "\033[37m",     # white
            "INFO": "\033[36m",      # cyan
            "WARNING": "\033[33m",   # yellow
            "ERROR": "\033[31m",     # red
            "CRITICAL": "\033[41m",  # red bg
        }
    RESET = "\033[0m"

    def __init__(self) -> None:
        super().__init__(self.TEMPLATE)

    def format(self, record: logging.LogRecord) -> str:
        # Prevent colors from leaking into other handlers
        original = record.levelname
        try:
            color = self.LEVEL_COLORS.get(original, "")
            record.levelname = f"{color}{original}{self.RESET}"
            return super().format(record)
        finally:
            record.levelname = original


def _setup_root_logger() -> None:
    import logging.handlers

    log_level = getattr(env, "LOG_LEVEL", "INFO").upper()
    # e.g.: https://example.com/logs
    log_http_url = getattr(env, "LOG_HTTP_URL", None)
    max_bytes = int(getattr(env, "LOG_MAX_BYTES", 5 * 1024 * 1024))
    backup_count = int(getattr(env, "LOG_BACKUP_COUNT", 5))

    # Create logs directory in the project root
    try:
        project_root = Path(__file__).resolve().parents[2]
    except Exception:
        project_root = Path.cwd()
    logs_dir = project_root / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / "app.log"

    root = logging.getLogger()
    root.setLevel(log_level)

    # Avoid duplication if already configured
    for h in list(root.handlers):
        root.removeHandler(h)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(_ColoredFormatter())
    console_handler.setLevel(log_level)
    root.addHandler(console_handler)

    file_handler = logging.handlers.RotatingFileHandler(
        filename=str(log_file),
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding="utf-8",
    )
    file_handler.setFormatter(logging.Formatter(_ColoredFormatter.TEMPLATE))
    file_handler.setLevel(logging.DEBUG)
    root.addHandler(file_handler)

    if log_http_url:
        try:
            parsed = urlparse(log_http_url)
            scheme = parsed.scheme or "http"
            netloc = parsed.netloc or parsed.path
            path = parsed.path if parsed.netloc else ""
            if parsed.query:
                path = f"{path}?{parsed.query}"
            secure = scheme == "https"
            http_handler = logging.handlers.HTTPHandler(
                netloc, path or "/", method="POST", secure=secure
            )
            http_handler.setLevel(log_level)
            http_handler.setFormatter(
                logging.Formatter(_ColoredFormatter.TEMPLATE)
            )
            root.addHandler(http_handler)
        except Exception:
            root.warning(
                "Falha ao configurar HTTP log handler; LOG_HTTP_URL=%s",
                log_http_url,
            )


def get_logger(name: str) -> logging.Logger:
    """Get a logger by name (after global configuration)."""
    return logging.getLogger(name)


_setup_root_logger()

logger_api = get_logger("api")
