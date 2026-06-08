"""
FINANCIAL CLASS & EDUCATION GENERATOR
Generates income, wealth, education level, profession, and related attributes.
Correlates: financial class ↔ education ↔ profession ↔ age ↔ lifestyle.
"""

import random

FINANCIAL_CLASSES = [
    "Very Poor",
    "Lower Middle Class",
    "Middle Class",
    "Upper Middle Class",
    "Upper Class",
    "Rich",
    "Extremely Rich",
    "Generational Wealth",
]

FINANCIAL_CLASS_WEIGHTS = [8, 20, 30, 22, 10, 6, 3, 1]

EDUCATION_LEVELS = [
    "No formal education",
    "Primary school",
    "Some secondary school",
    "Secondary school / High school diploma",
    "Vocational / Trade certificate",
    "Some college",
    "Associate degree",
    "Bachelor's degree",
    "Postgraduate diploma",
    "Master's degree",
    "PhD / Doctorate",
    "Professional degree (MD, JD, MBA)",
]

# Financial class → likely education
CLASS_EDUCATION_MAP = {
    "Very Poor":           ["No formal education", "Primary school", "Some secondary school", "Secondary school / High school diploma"],
    "Lower Middle Class":  ["Some secondary school", "Secondary school / High school diploma", "Vocational / Trade certificate", "Some college", "Associate degree"],
    "Middle Class":        ["Secondary school / High school diploma", "Vocational / Trade certificate", "Associate degree", "Bachelor's degree", "Some college"],
    "Upper Middle Class":  ["Bachelor's degree", "Postgraduate diploma", "Master's degree", "Professional degree (MD, JD, MBA)"],
    "Upper Class":         ["Bachelor's degree", "Master's degree", "PhD / Doctorate", "Professional degree (MD, JD, MBA)"],
    "Rich":                ["Bachelor's degree", "Master's degree", "PhD / Doctorate", "Professional degree (MD, JD, MBA)"],
    "Extremely Rich":      ["Bachelor's degree", "Master's degree", "MBA", "Professional degree (MD, JD, MBA)", "Some college"],
    "Generational Wealth": ["Bachelor's degree", "Master's degree", "MBA", "PhD / Doctorate", "Secondary school / High school diploma"],
}

# Education → profession pools
EDU_PROFESSION_MAP = {
    "No formal education":                    ["Farmhand", "Day laborer", "Street vendor", "Domestic worker", "Rickshaw driver", "Beggar", "Garbage collector"],
    "Primary school":                         ["Factory worker", "Street vendor", "Construction helper", "Domestic worker", "Fisher", "Farmhand"],
    "Some secondary school":                  ["Factory worker", "Security guard", "Shop assistant", "Delivery driver", "Cleaner"],
    "Secondary school / High school diploma": ["Retail worker", "Administrative assistant", "Taxi/Rideshare driver", "Warehouse worker", "Call center agent", "Cashier", "Barista"],
    "Vocational / Trade certificate":         ["Electrician", "Plumber", "Carpenter", "Mechanic", "Welder", "HVAC Technician", "Chef", "Hairdresser", "Cosmetologist"],
    "Some college":                           ["Sales representative", "Real estate agent", "Entrepreneur (small biz)", "Freelancer", "Insurance agent"],
    "Associate degree":                       ["Nursing assistant", "Dental hygienist", "Graphic designer", "Web developer", "Paralegal", "Accounting technician"],
    "Bachelor's degree":                      ["Software Engineer", "Marketing Manager", "Financial Analyst", "Teacher", "HR Manager", "Journalist", "Architect", "Civil Engineer", "Pharmacist", "Social Worker", "Designer", "Data Analyst", "Sales Manager", "Operations Manager"],
    "Postgraduate diploma":                   ["Senior Software Engineer", "Project Manager", "Business Analyst", "Product Manager", "Consultant"],
    "Master's degree":                        ["Data Scientist", "Research Scientist", "University Lecturer", "Strategy Consultant", "Senior Manager", "Economist", "Psychologist", "Policy Analyst"],
    "PhD / Doctorate":                        ["Professor", "Research Scientist", "Neuroscientist", "Physicist", "Biomedical Researcher", "Chief Scientist", "Postdoctoral Researcher"],
    "Professional degree (MD, JD, MBA)":      ["Doctor", "Lawyer", "CEO", "CFO", "Investment Banker", "Surgeon", "Cardiologist", "Corporate Attorney", "Management Consultant"],
}

# Profession → industry
PROFESSION_INDUSTRY_MAP = {
    "Software Engineer": "Technology",
    "Data Scientist": "Technology / Analytics",
    "Product Manager": "Technology",
    "Doctor": "Healthcare",
    "Surgeon": "Healthcare",
    "Nurse": "Healthcare",
    "Teacher": "Education",
    "Professor": "Education",
    "Lawyer": "Legal",
    "CEO": "Corporate / Business",
    "CFO": "Finance",
    "Investment Banker": "Finance",
    "Financial Analyst": "Finance",
    "Electrician": "Trades",
    "Plumber": "Trades",
    "Carpenter": "Trades",
    "Factory worker": "Manufacturing",
    "Farmer": "Agriculture",
    "Journalist": "Media",
    "Designer": "Creative / Arts",
    "Architect": "Construction / Design",
    "Barista": "Food & Beverage",
    "Chef": "Food & Beverage",
    "Retail worker": "Retail",
    "Taxi/Rideshare driver": "Transportation",
    "Delivery driver": "Logistics",
    "Security guard": "Security",
    "Entrepreneur (small biz)": "Business",
    "Freelancer": "Self-employed",
    "Social Worker": "Social Services",
    "Psychologist": "Healthcare / Mental Health",
    "Economist": "Research / Policy",
}

EMPLOYMENT_STATUSES = ["Employed full-time", "Employed part-time", "Self-employed", "Unemployed", "Student", "Retired", "Homemaker", "Freelancer", "Gig worker", "On leave"]


def get_income_range(financial_class: str, age: int) -> tuple:
    """Returns (annual_income_usd_min, annual_income_usd_max)."""
    base_ranges = {
        "Very Poor":           (0, 5_000),
        "Lower Middle Class":  (5_000, 25_000),
        "Middle Class":        (25_000, 75_000),
        "Upper Middle Class":  (75_000, 200_000),
        "Upper Class":         (200_000, 500_000),
        "Rich":                (500_000, 2_000_000),
        "Extremely Rich":      (2_000_000, 20_000_000),
        "Generational Wealth": (1_000_000, 50_000_000),
    }
    low, high = base_ranges[financial_class]

    # Age bonus: peak earning 40-55
    if age < 25:
        multiplier = 0.5
    elif age < 35:
        multiplier = 0.8
    elif age < 55:
        multiplier = 1.0
    elif age < 65:
        multiplier = 0.9
    else:
        multiplier = 0.4  # retired / pension

    return (int(low * multiplier), int(high * multiplier))


def generate_employment(age: int, financial_class: str, education: str) -> dict:
    """Determine employment status, profession, industry."""
    if age < 16:
        return {
            "employment_status": "Student",
            "profession": "Student",
            "industry": "Education",
            "years_of_experience": 0,
            "job_satisfaction_score": round(random.uniform(5, 9), 1),
            "has_side_hustle": False,
            "side_hustle_type": "None",
            "remote_work": "No",
        }

    if age < 22 and education in ["No formal education", "Primary school", "Some secondary school", "Secondary school / High school diploma"]:
        status = random.choices(["Student", "Employed part-time", "Gig worker"], weights=[50, 30, 20])[0]
    elif age > 62:
        status = random.choices(["Retired", "Employed part-time", "Self-employed", "Homemaker"], weights=[55, 20, 15, 10])[0]
    elif financial_class == "Very Poor":
        status = random.choices(["Employed full-time", "Gig worker", "Unemployed", "Employed part-time"], weights=[40, 30, 20, 10])[0]
    elif financial_class in ["Extremely Rich", "Generational Wealth"]:
        status = random.choices(["Self-employed", "Employed full-time", "Retired"], weights=[50, 40, 10])[0]
    else:
        status = random.choices(
            ["Employed full-time", "Self-employed", "Freelancer", "Employed part-time", "Unemployed", "Student", "Homemaker"],
            weights=[55, 12, 8, 8, 7, 6, 4]
        )[0]

    # Profession
    profession_pool = EDU_PROFESSION_MAP.get(education, ["Office worker"])
    # Add class-specific overrides
    if financial_class in ["Extremely Rich", "Generational Wealth"] and status in ["Self-employed", "Employed full-time"]:
        profession_pool += ["CEO", "Founder", "Board Member", "Investor", "Hedge Fund Manager", "Real Estate Mogul"]
    profession = random.choice(profession_pool)

    # Industry
    industry = PROFESSION_INDUSTRY_MAP.get(profession, "General")

    # Years of experience
    if status == "Student":
        yoe = 0
    elif age < 25:
        yoe = random.randint(0, 3)
    elif age < 35:
        yoe = random.randint(2, 12)
    elif age < 50:
        yoe = random.randint(8, 25)
    else:
        yoe = random.randint(15, 40)

    # Job satisfaction: higher for professional / rich, lower for manual / poor
    base_satisfaction = {
        "Very Poor": 4.5, "Lower Middle Class": 5.5, "Middle Class": 6.5,
        "Upper Middle Class": 7.0, "Upper Class": 7.5, "Rich": 7.8,
        "Extremely Rich": 8.0, "Generational Wealth": 7.5,
    }.get(financial_class, 6.5)
    job_satisfaction = round(min(10, max(1, random.gauss(base_satisfaction, 1.2))), 1)

    # Side hustle: more common in lower classes and millennials
    side_hustle_prob = {
        "Very Poor": 0.4, "Lower Middle Class": 0.35, "Middle Class": 0.3,
        "Upper Middle Class": 0.2, "Upper Class": 0.1, "Rich": 0.05,
        "Extremely Rich": 0.03, "Generational Wealth": 0.02,
    }.get(financial_class, 0.2)
    has_side_hustle = random.random() < side_hustle_prob
    side_hustle_type = random.choice([
        "Freelance writing", "Online tutoring", "Dropshipping", "Content creation",
        "Uber/Lyft driving", "Food delivery", "Etsy / Handmade goods", "Stock trading",
        "Crypto trading", "Photography", "Consulting", "Real estate renting", "None"
    ]) if has_side_hustle else "None"

    # Remote work: more common in tech / professional jobs
    remote_map = {
        "Technology": "Fully remote",
        "Technology / Analytics": "Fully remote",
        "Finance": random.choice(["Hybrid", "On-site"]),
        "Education": random.choice(["On-site", "Hybrid"]),
        "Healthcare": "On-site",
        "Trades": "On-site",
        "Manufacturing": "On-site",
        "Agriculture": "On-site",
        "Retail": "On-site",
    }
    remote_work = remote_map.get(industry, random.choice(["On-site", "Hybrid", "Fully remote"]))

    return {
        "employment_status": status,
        "profession": profession,
        "industry": industry,
        "years_of_experience": yoe,
        "job_satisfaction_score": job_satisfaction,
        "has_side_hustle": has_side_hustle,
        "side_hustle_type": side_hustle_type,
        "remote_work": remote_work,
    }


def generate_financials(age: int, financial_class: str, education: str, relationship: str, children: int) -> dict:
    low, high = get_income_range(financial_class, age)
    annual_income = random.randint(low, max(low + 1000, high))

    # Monthly budget
    monthly_income = annual_income / 12

    # Savings rate: richer saves more
    savings_rate_map = {
        "Very Poor": (-5, 5), "Lower Middle Class": (0, 10),
        "Middle Class": (5, 20), "Upper Middle Class": (15, 35),
        "Upper Class": (30, 50), "Rich": (40, 60),
        "Extremely Rich": (50, 75), "Generational Wealth": (60, 85),
    }
    s_low, s_high = savings_rate_map.get(financial_class, (5, 20))
    savings_rate_pct = round(random.uniform(s_low, s_high), 1)

    monthly_savings = round(monthly_income * savings_rate_pct / 100, 2)
    monthly_expenses = round(monthly_income - monthly_savings, 2)

    # Debt
    debt_levels = {
        "Very Poor": (5000, 30000),
        "Lower Middle Class": (10000, 60000),
        "Middle Class": (20000, 150000),
        "Upper Middle Class": (50000, 300000),
        "Upper Class": (0, 500000),
        "Rich": (0, 1000000),
        "Extremely Rich": (0, 5000000),
        "Generational Wealth": (0, 1000000),
    }
    d_low, d_high = debt_levels.get(financial_class, (0, 50000))
    has_debt = random.random() < {
        "Very Poor": 0.85, "Lower Middle Class": 0.75, "Middle Class": 0.65,
        "Upper Middle Class": 0.55, "Upper Class": 0.4, "Rich": 0.3,
        "Extremely Rich": 0.2, "Generational Wealth": 0.1,
    }.get(financial_class, 0.5)
    total_debt = random.randint(d_low, max(d_low + 1, d_high)) if has_debt else 0

    # Investment behavior
    invests = random.random() < {
        "Very Poor": 0.02, "Lower Middle Class": 0.1, "Middle Class": 0.35,
        "Upper Middle Class": 0.65, "Upper Class": 0.85, "Rich": 0.95,
        "Extremely Rich": 0.99, "Generational Wealth": 0.99,
    }.get(financial_class, 0.3)

    investment_types = []
    if invests:
        pool = ["Stocks", "Mutual funds", "Real estate", "Crypto", "Bonds", "ETFs", "Gold", "Angel investing", "Startup equity", "Art / Collectibles", "Private equity"]
        n = random.randint(1, 4 if financial_class in ["Upper Class", "Rich", "Extremely Rich", "Generational Wealth"] else 2)
        investment_types = random.sample(pool, min(n, len(pool)))

    # Credit score
    credit_base = {
        "Very Poor": (300, 550), "Lower Middle Class": (500, 650),
        "Middle Class": (600, 720), "Upper Middle Class": (680, 800),
        "Upper Class": (720, 850), "Rich": (750, 850),
        "Extremely Rich": (780, 850), "Generational Wealth": (800, 850),
    }.get(financial_class, (600, 720))
    credit_score = random.randint(*credit_base)

    # Home ownership
    home_owner_prob = {
        "Very Poor": 0.05, "Lower Middle Class": 0.2, "Middle Class": 0.45,
        "Upper Middle Class": 0.70, "Upper Class": 0.90, "Rich": 0.95,
        "Extremely Rich": 0.99, "Generational Wealth": 0.99,
    }.get(financial_class, 0.4)
    owns_home = random.random() < home_owner_prob

    # Car ownership
    car_prob = {
        "Very Poor": 0.15, "Lower Middle Class": 0.45, "Middle Class": 0.75,
        "Upper Middle Class": 0.90, "Upper Class": 0.95, "Rich": 0.98,
        "Extremely Rich": 0.99, "Generational Wealth": 0.99,
    }.get(financial_class, 0.6)
    has_car = random.random() < car_prob
    car_type = "None"
    if has_car:
        car_pools = {
            "Very Poor":           ["Used compact", "Old sedan"],
            "Lower Middle Class":  ["Used compact", "Budget sedan", "Used SUV"],
            "Middle Class":        ["Sedan", "Compact SUV", "Hatchback", "Minivan"],
            "Upper Middle Class":  ["Midsize SUV", "Luxury sedan", "Crossover", "German brand"],
            "Upper Class":         ["Luxury SUV", "BMW", "Mercedes", "Audi", "Tesla"],
            "Rich":                ["Ferrari", "Porsche", "Lamborghini", "Bentley", "Multiple cars"],
            "Extremely Rich":      ["Bugatti", "Rolls-Royce", "Private jet shuttle", "Supercar collection"],
            "Generational Wealth": ["Classic car collection", "Rolls-Royce", "Multiple luxury vehicles"],
        }
        car_type = random.choice(car_pools.get(financial_class, ["Sedan"]))

    # Financial stress
    stress_levels = {
        "Very Poor": (7, 10), "Lower Middle Class": (5, 9),
        "Middle Class": (3, 7), "Upper Middle Class": (2, 6),
        "Upper Class": (1, 4), "Rich": (1, 3),
        "Extremely Rich": (1, 2), "Generational Wealth": (1, 2),
    }
    s1, s2 = stress_levels.get(financial_class, (3, 7))
    financial_stress = round(random.uniform(s1, s2), 1)

    return {
        "financial_class": financial_class,
        "annual_income_usd": annual_income,
        "monthly_income_usd": round(monthly_income, 2),
        "monthly_savings_usd": monthly_savings,
        "monthly_expenses_usd": monthly_expenses,
        "savings_rate_pct": savings_rate_pct,
        "has_debt": has_debt,
        "total_debt_usd": total_debt,
        "debt_types": random.choice(["Student loan", "Mortgage", "Car loan", "Credit card", "Personal loan", "Medical debt", "None"]) if has_debt else "None",
        "credit_score": credit_score,
        "invests": invests,
        "investment_types": "; ".join(investment_types) if investment_types else "None",
        "owns_home": owns_home,
        "has_car": has_car,
        "car_type": car_type,
        "financial_stress_score": financial_stress,
        "impulse_buyer": random.choices(["Yes", "No", "Sometimes"], weights=[20, 45, 35])[0],
        "uses_budget_app": random.choices(["Yes", "No"], weights=[30, 70])[0],
        "has_insurance": random.choices(
            ["Health + Life + Car", "Health only", "None", "Full package"],
            weights=[30, 25, 20, 25]
        )[0],
        "financial_literacy_score": round(random.gauss(
            {"Very Poor": 3, "Lower Middle Class": 4, "Middle Class": 5.5,
             "Upper Middle Class": 7, "Upper Class": 8, "Rich": 8.5,
             "Extremely Rich": 9, "Generational Wealth": 8.5}.get(financial_class, 5), 1.5), 1),
    }