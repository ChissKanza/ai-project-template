from src.metrics import rmse


def test_rmse_is_zero_for_perfect_predictions():
    assert rmse([1, 2, 3], [1, 2, 3]) == 0.0


def test_rmse_known_value():
    assert rmse([0, 0], [3, 4]) == 12.5 ** 0.5
