from src.evaluation.metrics import mae, mape, rmse


def test_perfect_prediction_has_zero_error():
    assert rmse([1, 2, 3], [1, 2, 3]) == 0
    assert mae([1, 2, 3], [1, 2, 3]) == 0
    assert mape([1, 2, 3], [1, 2, 3]) == 0


def test_known_errors():
    assert mae([100, 200], [110, 180]) == 15
    assert round(rmse([100, 200], [110, 180]), 4) == round((250) ** 0.5, 4)
    assert round(mape([100, 200], [110, 180]), 4) == 0.1
