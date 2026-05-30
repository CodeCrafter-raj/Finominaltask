def get_default_bounds(num_assets):
    """
    Default portfolio bounds:
    0% <= weight <= 100%
    """

    return [(0, 1)] * num_assets


def get_weight_sum_constraint():
    """
    Sum of weights must equal 1.
    """

    return {
        "type": "eq",
        "fun": lambda weights: sum(weights) - 1
    }