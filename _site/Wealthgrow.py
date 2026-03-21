import matplotlib.pyplot as plt
import numpy as np

def simulate_wealth(
    monthly_investment,
    annual_return_rate,
    starting_balance=0,
    years=30
):
    monthly_rate = annual_return_rate / 100 / 12
    months = years * 12

    balance = starting_balance
    balances = []
    timeline_years = []

    for month in range(1, months + 1):
        balance = balance * (1 + monthly_rate) + monthly_investment
        balances.append(balance)
        timeline_years.append(month / 12)

    return timeline_years, balances


if __name__ == "__main__":
    # Example parameters
    monthly = 2_000
    annual_return = 7
    start = 0
    # Compare with
    monthly2 = 2_000
    annual_return2 = 7
    start2 = 150_000
    
    # Simulate wealth growth for both scenarios
    years, balances = simulate_wealth(
        monthly_investment=monthly,
        annual_return_rate=annual_return,
        starting_balance=start,
        years=10
    )
    
    years2, balances2 = simulate_wealth(
        monthly_investment=monthly2,
        annual_return_rate=annual_return2,
        starting_balance=start2,
        years=10
    )

    plt.figure()
    plt.plot(years, balances, label=f"${monthly}/month at {annual_return}%")
    plt.plot(years2, balances2, label=f"${monthly2}/month at {annual_return2}%") 
    plt.xlabel("Years")
    plt.ylabel("Portfolio Value ($)")
    plt.title("Wealth Growth Over 30 Years")
    plt.legend()
    plt.grid(True)
    plt.show()

    print("\n📈 Wealth Growth Simulation Completed")
    
    
    monthly_v = 1000
    annual_return_v = np.linspace(5, 10, 100)  # Varying return rates from 5% to 10%
    start_v = np.linspace(0, 200_000, 100)  # Varying starting balances from $0 to $200,000
    
    years_v, balances_v = simulate_wealth(
        monthly_investment=monthly_v,
        annual_return_rate=annual_return_v,
        starting_balance=start_v,
        years=10
    )
    
    plt.imshow(balances_v, extent=[0, 10, 0, 200_000], aspect='auto', origin='lower', cmap='viridis')
    #äquipotential lines
    plt.contour(balances_v, extent=[0, 10, 0, 200_000], colors='white', linewidths=0.5)
    
    plt.colorbar(label='Final Portfolio Value ($)')
    plt.xlabel('Years')
    plt.ylabel('Starting Balance ($)')
    plt.title('Wealth Growth Heatmap')
    plt.show()
    