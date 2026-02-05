Here is the plain text for your README file. I have written this exactly how a developer would write it—direct, slightly opinionated, and focused on the "why" and "how."

Copy and paste the text below into your `README.md` file.

---

# Project: Automated DCF Valuation Engine

### Why I built this

I’m an engineering student with a strong interest in Finance. While learning about equity research, I realized that most valuation models are stuck in rigid Excel sheets. If I wanted to see how a 1% change in inflation affects a stock's price, I had to manually update cells and check for broken formulas.

I built this Python tool to automate that process. It allows me to run a Discounted Cash Flow (DCF) valuation in seconds and focus on the actual analysis rather than the data entry.

### About the Model (Case Study: CDSL)

This project currently values **Central Depository Services Ltd (CDSL)**. I chose CDSL because it's a classic Indian mid-cap growth story with a debt-free balance sheet, making it perfect for a Free Cash Flow to Firm (FCFF) model.

**My Methodology:**
Instead of a basic single-stage model, I wrote a **2-Stage Growth Model** to be more realistic:

* **Stage 1 (High Growth):** I assumed **25% growth** for the first 5 years (FY25-30) driven by the surge in new Demat accounts.
* **Stage 2 (Stable Growth):** I faded the growth down to **15%** for years 6-10 as the market matures.
* **Terminal Value:** Used a **6%** rate (matching India's long-term GDP outlook) for the years beyond.

### How it works

The script takes the core financial inputs (FCF, WACC, Debt, Shares) and performs the following:

1. Projects cash flows for 10 years based on the growth phases.
2. Discounts them back to today's value using the WACC (12%).
3. Calculates the Terminal Value (often the biggest part of the valuation).
4. Adjusts for Net Debt to find the final Equity Value per share.

### How to run it

1. Clone this repo.
2. Make sure you have Python installed.
3. Run the script in your terminal:
`python dcf_model.py`

### Future features I'm working on

* Connecting this to the `yfinance` API to fetch live prices automatically.
* Adding a "Monte Carlo" simulation to test risk scenarios (e.g., what if growth drops to 10%?).

---

*Note: This is a personal project for educational purposes. It demonstrates how to translate financial logic into code.*
