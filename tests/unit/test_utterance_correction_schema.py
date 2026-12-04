import pytest
from pydantic import ValidationError

from app.schemas.annotation import UtteranceCorrection


def _row(status):
    return dict(utterance_index=41, text="x", start=242.621667, end=239.841667, status=status)


@pytest.mark.parametrize("status", ["MERGED", "FAILED"])
def test_inverted_span_allowed_for_rows_without_footage(status):
    assert UtteranceCorrection(**_row(status)).status == status


@pytest.mark.parametrize("status", ["OK", "DRAFT", None])
def test_inverted_span_rejected_otherwise(status):
    with pytest.raises(ValidationError):
        UtteranceCorrection(**_row(status))
