from unittest.mock import Mock
from lab_game import get_random_item, award_badge


def test_get_random_item():
    rng = Mock()
    rng.choice.return_value = "sword"

    result = get_random_item("Alice", rng=rng)

    assert result == "Alice found a sword"


def test_award_badge():
    logger = Mock()

    award_badge("Alice", "Gold Star", logger)

    logger.log.assert_called_once_with("Alice earned Gold Star")