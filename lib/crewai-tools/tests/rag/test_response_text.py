from types import SimpleNamespace
from typing import cast

import requests

from crewai_tools.rag.loaders.utils import _response_text


def test_response_text_rejects_unsafe_declared_charset() -> None:
    response = SimpleNamespace(
        encoding="utf-7",
        headers={"Content-Type": "text/plain; charset=utf-7"},
        content="café".encode(),
        text="garbage",
    )

    assert _response_text(cast(requests.Response, response)) == "café"
