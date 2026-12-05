
import json
import logging
import time
from contextlib import contextmanager
from datetime import datetime, timezone


class JsonFormatter(logging.Formatter):
    """Format logs as structured JSON."""

    def format(self, record):
        log_data = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        for key in ("event", "pipeline", "duration_seconds"):
            if hasattr(record, key):
                log_data[key] = getattr(record, key)

        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data)


def configure_logging(level=logging.INFO):
    """Configure application-wide structured logging."""

    root = logging.getLogger()
    root.setLevel(level)

    if not root.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(JsonFormatter())
        root.addHandler(handler)


@contextmanager
def pipeline_run(name: str):
    """Log pipeline lifecycle and execution duration."""

    logger = logging.getLogger("securitybro.pipeline")
    start = time.perf_counter()

    logger.info(
        "Pipeline started",
        extra={"event": "pipeline_started", "pipeline": name},
    )

    try:
        yield
    except Exception:
        logger.exception(
            "Pipeline failed",
            extra={"event": "pipeline_failed", "pipeline": name},
        )
        raise
    else:
        logger.info(
            "Pipeline completed",
            extra={
                "event": "pipeline_completed",
                "pipeline": name,
                "duration_seconds": round(time.perf_counter() - start, 2),
            },
        )
