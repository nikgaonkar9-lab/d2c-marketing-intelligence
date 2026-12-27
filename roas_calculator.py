
"""
D2C Marketing Intelligence Toolkit
Module: ROAS and POAS Calculator

ROAS = Attributed Revenue / Advertising Spend
POAS = Attributed Gross Profit / Advertising Spend
"""


def calculate_performance(
    ad_spend,
    attributed_revenue,
    cost_of_goods_sold,
    other_variable_costs=0
):
    """Calculate key paid marketing efficiency metrics."""

    values = [
        ad_spend,
        attributed_revenue,
        cost_of_goods_sold,
        other_variable_costs
    ]

    if any(value < 0 for value in values):
        raise ValueError("All inputs must be zero or positive.")

    if ad_spend == 0:
        raise ValueError("Advertising spend must be greater than zero.")

    if cost_of_goods_sold + other_variable_costs > attributed_revenue:
        raise ValueError("Total costs cannot exceed attributed revenue.")

    gross_profit = attributed_revenue - cost_of_goods_sold

    contribution_profit = (
        attributed_revenue
        - cost_of_goods_sold
        - other_variable_costs
    )

    roas = attributed_revenue / ad_spend
    poas = contribution_profit / ad_spend

    return {
        "ad_spend": ad_spend,
        "revenue": attributed_revenue,
        "gross_profit": gross_profit,
        "contribution_profit": contribution_profit,
        "roas": roas,
        "poas": poas
    }


def display_results(results):
    """Display marketing performance results."""

    print("\n===== D2C MARKETING PERFORMANCE =====")

    print(f"Advertising Spend: ₹{results['ad_spend']:,.2f}")
    print(f"Attributed Revenue: ₹{results['revenue']:,.2f}")
    print(f"Gross Profit: ₹{results['gross_profit']:,.2f}")
    print(
        f"Contribution Profit: "
        f"₹{results['contribution_profit']:,.2f}"
    )

    print("-------------------------------------")

    print(f"ROAS: {results['roas']:.2f}x")
    print(f"POAS: {results['poas']:.2f}x")

    print("=====================================")


if __name__ == "__main__":

    # Sample D2C marketing data
    performance = calculate_performance(
        ad_spend=100000,
        attributed_revenue=500000,
        cost_of_goods_sold=200000,
        other_variable_costs=50000
    )

    display_results(performance)
