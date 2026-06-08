"""
FINANCIAL BEHAVIOR — DEEP DOMAIN
Spending breakdown by category, banking habits, crypto, real estate,
insurance portfolio, tax behavior, financial trauma, generational wealth.
"""
import random

BANKS = {
    "Very Poor":           ["No bank account","Mobile money (M-Pesa)","Credit union","Post office savings"],
    "Lower Middle Class":  ["Public sector bank","Credit union","Regional bank","Chase (basic)","Wells Fargo"],
    "Middle Class":        ["Chase","Wells Fargo","Bank of America","HDFC","SBI","Barclays","DBS"],
    "Upper Middle Class":  ["Chase Private","HSBC","CitiBank","Standard Chartered","Axis Bank"],
    "Upper Class":         ["J.P. Morgan","Goldman Sachs Private","UBS","Credit Suisse","Citi Private"],
    "Rich":                ["J.P. Morgan Private","Goldman Sachs","Rothschild & Co","Morgan Stanley Wealth"],
    "Extremely Rich":      ["Goldman Sachs Private","UBS Ultra","Pictet","Lombard Odier"],
    "Generational Wealth": ["Family office","Goldman Sachs","Rothschild","Coutts"],
}

CRYPTO_COINS = ["Bitcoin","Ethereum","Solana","XRP","Cardano","Dogecoin","USDT","BNB","Polkadot","Avalanche"]
REAL_ESTATE_TYPES = ["Primary residence","Rental property","Vacation home","Commercial property","REIT","Land"]
TAX_BEHAVIOR = ["Files on time every year","Always files late","Uses accountant/CPA","DIY (TurboTax etc.)",
                 "Evades / under-reports","No tax liability","Does not file (informal economy)"]

def generate_finance_deep(age: int, financial_class: str, personality: dict,
                           annual_income: int) -> dict:
    conscientiousness = personality["personality_conscientiousness"]
    impulsiveness = personality["impulsiveness"]
    risk_tol = personality["risk_tolerance"]
    ambition = personality["ambition_score"]

    # ── Banking ──────────────────────────────────────────────────────────────
    primary_bank = random.choice(BANKS.get(financial_class, ["Chase"]))
    has_checking  = primary_bank != "No bank account"
    has_savings   = has_checking and random.random() > 0.2
    has_brokerage = random.random() < {"Very Poor":0.01,"Lower Middle Class":0.05,
                                        "Middle Class":0.25,"Upper Middle Class":0.60,
                                        "Upper Class":0.85,"Rich":0.97,
                                        "Extremely Rich":0.99,"Generational Wealth":0.99}.get(financial_class, 0.3)
    has_offshore_account = random.random() < {"Very Poor":0.0,"Lower Middle Class":0.0,
                                               "Middle Class":0.01,"Upper Middle Class":0.03,
                                               "Upper Class":0.10,"Rich":0.25,
                                               "Extremely Rich":0.55,"Generational Wealth":0.75}.get(financial_class, 0.02)
    num_credit_cards = random.choices([0,1,2,3,4,5,6],
                                       weights=[15,25,25,18,10,5,2])[0]
    credit_utilization_pct = round(random.gauss(
        {"Very Poor":80,"Lower Middle Class":60,"Middle Class":40,
         "Upper Middle Class":25,"Upper Class":15,"Rich":10,
         "Extremely Rich":5,"Generational Wealth":3}.get(financial_class, 35), 12
    ), 1)
    credit_utilization_pct = round(max(0, min(100, credit_utilization_pct)), 1)

    # ── Monthly spend breakdown ───────────────────────────────────────────────
    monthly = annual_income / 12
    def spend(pct_range):
        lo, hi = pct_range
        return round(monthly * random.uniform(lo/100, hi/100), 2)

    food_pct       = (30, 60) if financial_class == "Very Poor" else (15, 35) if financial_class in ["Lower Middle Class","Middle Class"] else (8, 20)
    housing_pct    = (35, 60) if financial_class in ["Very Poor","Lower Middle Class"] else (20, 40) if financial_class == "Middle Class" else (10, 30)
    transport_pct  = (5, 20)
    entertainment_pct = (2, 8) if financial_class in ["Very Poor","Lower Middle Class"] else (5, 20)
    clothing_pct   = (2, 6)
    healthcare_pct = (3, 10) if age > 40 else (1, 5)
    education_pct  = (0, 5) if age > 30 else (0, 15)

    spend_food         = spend(food_pct)
    spend_housing      = spend(housing_pct)
    spend_transport    = spend(transport_pct)
    spend_entertainment = spend(entertainment_pct)
    spend_clothing     = spend(clothing_pct)
    spend_healthcare   = spend(healthcare_pct)
    spend_education    = spend(education_pct)
    spend_misc         = round(monthly * random.uniform(0.02, 0.08), 2)

    # ── Emergency fund ────────────────────────────────────────────────────────
    months_emergency_fund = random.choices([0, 1, 3, 6, 12, 24, 36],
                                            weights=[
                                                {"Very Poor":50,"Lower Middle Class":30,"Middle Class":15,
                                                 "Upper Middle Class":8,"Upper Class":3,"Rich":1,
                                                 "Extremely Rich":0,"Generational Wealth":0}.get(financial_class,10),
                                                15,20,25,15,8,7
                                            ])[0]

    # ── Crypto ────────────────────────────────────────────────────────────────
    owns_crypto = random.random() < (0.03 + risk_tol*0.3 + (0.15 if age < 40 else 0) +
                                      (0.1 if financial_class not in ["Very Poor","Lower Middle Class"] else 0))
    crypto_portfolio_usd = round(random.uniform(50, 500000) *
                                  {"Very Poor":0.1,"Lower Middle Class":0.3,"Middle Class":0.7,
                                   "Upper Middle Class":1.5,"Upper Class":3,"Rich":8,
                                   "Extremely Rich":20,"Generational Wealth":15}.get(financial_class,1.0), 2) if owns_crypto else 0
    crypto_coins_held = random.sample(CRYPTO_COINS, k=random.randint(1,4)) if owns_crypto else []
    crypto_pnl_experience = random.choices(["Significant profit","Small profit","Break-even",
                                             "Small loss","Major loss","Never tracked"],
                                            weights=[15,20,20,20,15,10])[0] if owns_crypto else "N/A"

    # ── Real estate ───────────────────────────────────────────────────────────
    num_properties = {
        "Very Poor":0, "Lower Middle Class":random.choices([0,1], weights=[80,20])[0],
        "Middle Class":random.choices([0,1,2], weights=[55,35,10])[0],
        "Upper Middle Class":random.choices([1,2,3], weights=[50,35,15])[0],
        "Upper Class":random.choices([1,2,3,4], weights=[25,30,25,20])[0],
        "Rich":random.choices([2,3,4,5,8], weights=[15,20,25,25,15])[0],
        "Extremely Rich":random.choices([3,5,8,12,20], weights=[10,20,30,25,15])[0],
        "Generational Wealth":random.choices([5,10,20,50], weights=[15,30,35,20])[0],
    }.get(financial_class, 0)

    re_types = random.sample(REAL_ESTATE_TYPES, min(num_properties, len(REAL_ESTATE_TYPES))) if num_properties > 0 else []
    total_property_value = round(num_properties * random.uniform(100000, 5000000) *
                                  {"Very Poor":0,"Lower Middle Class":0.3,"Middle Class":0.8,
                                   "Upper Middle Class":1.5,"Upper Class":3,"Rich":8,
                                   "Extremely Rich":25,"Generational Wealth":50}.get(financial_class,1.0), 2)
    rental_income_monthly = round(total_property_value * 0.003, 2) if num_properties > 1 else 0

    # ── Insurance portfolio ───────────────────────────────────────────────────
    has_life_ins    = random.random() < {"Very Poor":0.10,"Lower Middle Class":0.30,
                                          "Middle Class":0.55,"Upper Middle Class":0.78,
                                          "Upper Class":0.92,"Rich":0.98,
                                          "Extremely Rich":0.99,"Generational Wealth":0.99}.get(financial_class, 0.5)
    life_ins_coverage = round(random.uniform(50000, 5000000), 2) if has_life_ins else 0
    has_health_ins  = random.random() < {"Very Poor":0.25,"Lower Middle Class":0.50,
                                          "Middle Class":0.75,"Upper Middle Class":0.90,
                                          "Upper Class":0.97,"Rich":0.99,
                                          "Extremely Rich":1.0,"Generational Wealth":1.0}.get(financial_class, 0.7)
    has_home_ins    = random.random() < 0.60
    has_disability_ins = random.random() < {"Very Poor":0.02,"Lower Middle Class":0.08,
                                             "Middle Class":0.25,"Upper Middle Class":0.55,
                                             "Upper Class":0.80,"Rich":0.95}.get(financial_class, 0.3)

    # ── Tax behavior ──────────────────────────────────────────────────────────
    tax_behavior = random.choices(
        TAX_BEHAVIOR,
        weights=[40,10,25,20,3,5,7]
    )[0]
    effective_tax_rate_pct = round(random.gauss(
        {"Very Poor":2,"Lower Middle Class":8,"Middle Class":18,
         "Upper Middle Class":28,"Upper Class":35,"Rich":32,
         "Extremely Rich":28,"Generational Wealth":22}.get(financial_class,15), 3
    ), 1)
    effective_tax_rate_pct = round(max(0, min(50, effective_tax_rate_pct)), 1)
    annual_tax_paid = round(annual_income * effective_tax_rate_pct / 100, 2)

    # ── Financial trauma / scarcity mindset ──────────────────────────────────
    financial_trauma = random.random() < {"Very Poor":0.65,"Lower Middle Class":0.45,
                                           "Middle Class":0.25,"Upper Middle Class":0.12,
                                           "Upper Class":0.06,"Rich":0.03,
                                           "Extremely Rich":0.02,"Generational Wealth":0.01}.get(financial_class, 0.2)
    scarcity_mindset_score = round(min(10, max(1, random.gauss(
        {"Very Poor":8,"Lower Middle Class":6.5,"Middle Class":4.5,
         "Upper Middle Class":3,"Upper Class":2,"Rich":1.5,
         "Extremely Rich":1,"Generational Wealth":1}.get(financial_class, 4), 1.5
    ))), 1)

    # ── Net worth ─────────────────────────────────────────────────────────────
    nw_ranges = {
        "Very Poor":(-10000, 1000), "Lower Middle Class":(0, 30000),
        "Middle Class":(5000, 200000), "Upper Middle Class":(50000, 800000),
        "Upper Class":(500000, 5000000), "Rich":(2000000, 50000000),
        "Extremely Rich":(20000000, 500000000), "Generational Wealth":(50000000, 2000000000),
    }
    nw_lo, nw_hi = nw_ranges.get(financial_class, (0, 100000))
    net_worth = random.randint(nw_lo, nw_hi)

    # ── FIRE movement interest ────────────────────────────────────────────────
    interested_in_fire = random.random() < (ambition*0.4 + conscientiousness*0.3 +
                                             (0.2 if age < 40 else 0))

    return {
        # Banking
        "primary_bank": primary_bank,
        "has_checking_account": has_checking,
        "has_savings_account": has_savings,
        "has_brokerage_account": has_brokerage,
        "has_offshore_account": has_offshore_account,
        "number_of_credit_cards": num_credit_cards,
        "credit_card_utilization_pct": credit_utilization_pct,
        "months_of_emergency_fund": months_emergency_fund,

        # Monthly spend breakdown
        "monthly_spend_food_usd": spend_food,
        "monthly_spend_housing_usd": spend_housing,
        "monthly_spend_transport_usd": spend_transport,
        "monthly_spend_entertainment_usd": spend_entertainment,
        "monthly_spend_clothing_usd": spend_clothing,
        "monthly_spend_healthcare_usd": spend_healthcare,
        "monthly_spend_education_usd": spend_education,
        "monthly_spend_misc_usd": spend_misc,

        # Crypto
        "owns_crypto": owns_crypto,
        "crypto_portfolio_value_usd": crypto_portfolio_usd,
        "crypto_coins_held": "; ".join(crypto_coins_held) if crypto_coins_held else "None",
        "crypto_pnl_experience": crypto_pnl_experience,

        # Real estate
        "number_of_properties_owned": num_properties,
        "real_estate_types": "; ".join(re_types) if re_types else "None",
        "total_property_value_usd": total_property_value,
        "monthly_rental_income_usd": rental_income_monthly,

        # Insurance
        "has_life_insurance": has_life_ins,
        "life_insurance_coverage_usd": life_ins_coverage,
        "has_health_insurance": has_health_ins,
        "has_home_insurance": has_home_ins,
        "has_disability_insurance": has_disability_ins,

        # Tax
        "tax_filing_behavior": tax_behavior,
        "effective_tax_rate_pct": effective_tax_rate_pct,
        "annual_tax_paid_usd": annual_tax_paid,

        # Wealth psychology
        "has_experienced_financial_trauma": financial_trauma,
        "scarcity_mindset_score": scarcity_mindset_score,
        "estimated_net_worth_usd": net_worth,
        "interested_in_fire_movement": interested_in_fire,
        "has_written_will_or_estate_plan": random.random() < (0.05 + (0.4 if age > 50 else 0) +
                                                               (0.3 if financial_class in ["Rich","Extremely Rich","Generational Wealth"] else 0)),
    }