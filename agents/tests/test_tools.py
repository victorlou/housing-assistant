"""Unit tests for tools."""
import pytest
from tools.score_affordability import score_affordability

class TestScoreAffordability:
    def test_returns_valid_range(self):
        """Test score between 0.0 and 1.0."""
        for income in [20000, 60000, 120000]:
            score = score_affordability("test-suburb", income)
            assert 0.0 <= score <= 1.0
