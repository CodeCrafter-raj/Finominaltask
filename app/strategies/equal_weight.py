def optimize(portfolio):
    """
    Equal weight allocation.
    """

    num_assets = len(portfolio)

    equal_weight = round(
        100 / num_assets,
        2
    )

    optimized_weights = {}

    for asset in portfolio:
        optimized_weights[
            asset.ticker
        ] = equal_weight

    return optimized_weights