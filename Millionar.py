def years_to_millionaire(
    monthly_investment,
    annual_return_rate,
    starting_balance=0,
    target=1_000_000
):
    balance = starting_balance
    monthly_rate = annual_return_rate / 100 / 12
    months = 0

    while balance < target:
        balance = balance * (1 + monthly_rate) + monthly_investment
        months += 1

    years = months // 12
    remaining_months = months % 12

    return years, remaining_months, balance


if __name__ == "__main__":
    monthly = float(input("Monthly investment amount ($): "))
    annual_return = float(input("Expected annual return (%): "))
    start = float(input("Starting balance ($, enter 0 if none): "))

    years, months, final_balance = years_to_millionaire(
        monthly_investment=monthly,
        annual_return_rate=annual_return,
        starting_balance=start
    )

    print("\n📈 Results")
    print(f"You become a millionaire in {years} years and {months} months.")
    print(f"Final balance: ${final_balance:,.2f}")
