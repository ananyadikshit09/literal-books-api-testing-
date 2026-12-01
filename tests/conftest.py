
import pytest


@pytest.fixture(scope="module")
def vcr_config():
    return {
        "match_on": ["method", "uri", "body"],
        "filter_headers": ["authorization", "cookie", "x-api-key"],
        "decode_compressed_response": True,
        "record_on_exception": True
    }
