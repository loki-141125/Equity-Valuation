import pandas as pd

"""
Equity Research Tool: Automated DCF Valuation
Author: LOKESWARAN S
Date: Feb 2026
Description: 
    A 2-stage Discounted Cash Flow (DCF) model to determine the intrinsic value 
    of mid-cap growth stocks. Currently configured for CDSL (Central Depository Services Ltd).
"""

def run_valuation_model():
    # ==========================================
    # 1. INPUT ASSUMPTIONS (Base Case - FY25)
    # ==========================================
    stock_ticker = "CDSL"
    
    # Cash Flow & Balance Sheet Inputs (in ₹ Cr)
    current_fcf = 500.0          # Free Cash Flow to Firm (TTM)
    cash_and_equivalents = 1200.0
    total_debt = 0.0             # Zero debt company
    shares_outstanding = 20.9    # In Crores

    # Projections
    stage1_growth = 0.25         # 25% CAGR for Years 1-5 (High Growth Phase)
    stage2_growth = 0.15         # 15% CAGR for Years 6-10 (Maturation Phase)
    terminal_growth = 0.06       # 6% Terminal Growth (Matches India GDP outlook)
    wacc = 0.12                  # 12% Cost of Capital (Discount Rate)

    # ==========================================
    # 2. CALCULATION ENGINE
    # ==========================================
    
    print(f"\n--- Valuation Report: {stock_ticker} ---")
    print(f"{'Year':<6} | {'Growth':<8} | {'FCF (₹ Cr)':<15} | {'PV (₹ Cr)':<15}")
    print("-" * 55)

    fcf_projections = []
    discounted_values = []
    running_fcf = current_fcf

    # Loop for 10-year projection
    for year in range(1, 11):
        # Switch growth rates after Year 5
        growth_rate = stage1_growth if year <= 5 else stage2_growth
        
        # Calculate Future Cash Flow
        running_fcf = running_fcf * (1 + growth_rate)
        
        # Discount to Present Value
        present_value = running_fcf / ((1 + wacc) ** year)
        
        # Store data
        fcf_projections.append(running_fcf)
        discounted_values.append(present_value)
        
        print(f"{year:<6} | {int(growth_rate*100)}%      | {running_fcf:,.1f}".ljust(33) + f"| {present_value:,.1f}")

    print("-" * 55)

    # Terminal Value Calculation (Gordon Growth Model)
    # TV = [Final Year FCF * (1 + g)] / (WACC - g)
    terminal_value_raw = (fcf_projections[-1] * (1 + terminal_growth)) / (wacc - terminal_growth)
    terminal_value_pv = terminal_value_raw / ((1 + wacc) ** 10)

    # ==========================================
    # 3. FINAL OUTPUT
    # ==========================================
    
    enterprise_value = sum(discounted_values) + terminal_value_pv
    net_debt = total_debt - cash_and_equivalents
    equity_value = enterprise_value - net_debt
    intrinsic_price = equity_value / shares_outstanding

    print(f"\nMetric                          | Value")
    print("-" * 40)
    print(f"PV of 10yr Cash Flows           | ₹ {sum(discounted_values):,.1f} Cr")
    print(f"PV of Terminal Value            | ₹ {terminal_value_pv:,.1f} Cr")
    print(f"Enterprise Value                | ₹ {enterprise_value:,.1f} Cr")
    print(f"Less: Net Debt (Cash Added)     | ₹ {abs(net_debt):,.1f} Cr")
    print("-" * 40)
    print(f"Total Equity Value              | ₹ {equity_value:,.1f} Cr")
    print(f"Intrinsic Share Price           | ₹ {intrinsic_price:,.2f}")
    print("-" * 40)

if __name__ == "__main__":
    run_valuation_model()