#!/usr/bin/env python3
"""Health check for the container image.

The check has to know which application is running, because the Streamlit
application answers on /_stcore/health and the WhatsApp bot answers on
/health.
"""

from __future__ import annotations

import os
import sys
import urllib.error
import urllib.request


def main() -> int:
    """Return 0 when the application answers, 1 when it does not."""
    port = os.environ.get("PORT", "8501")
    path = "/health" if os.environ.get("APP_MODE", "app") == "bot" else "/_stcore/health"
    url = "http://127.0.0.1:%s%s" % (port, path)
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return 0 if response.status == 200 else 1
    except (urllib.error.URLError, OSError):
        return 1


if __name__ == "__main__":
    sys.exit(main())
