"""
HOME ENVIRONMENT — DEEP VERSION
Room-by-room detail: type, BHK layout, furnishings (bed size/cost, TV brand/size/cost,
kitchen appliances with make/model/cost), cleanliness, décor style, shared occupants,
windows, rent/mortgage breakdown, neighbourhood, internet speed, utility bills, etc.
"""

import random

HOME_TYPES = ["Studio apartment", "1BHK apartment", "2BHK apartment", "3BHK apartment",
              "4BHK apartment", "Independent house (2BHK)", "Independent house (3BHK)",
              "Independent house (4BHK+)", "Villa", "Penthouse", "Condo",
              "Shared room / PG", "Mobile home / Trailer", "Farm / Rural property",
              "Townhouse", "Tiny home"]

DECOR_STYLES = ["Minimalist", "Modern / Contemporary", "Bohemian", "Industrial",
                "Scandinavian", "Traditional / Classic", "Eclectic", "Maximalist",
                "Rustic / Farmhouse", "Mid-century modern", "Coastal", "No particular style"]

NEIGHBORHOOD_TYPES = ["Urban core / City centre", "Inner suburb", "Outer suburb",
                       "Gated community", "Rural village", "Semi-urban township",
                       "Coastal / Beachside", "Mountain / Hill station", "Industrial area"]

KITCHEN_TYPES = ["Open kitchen", "Closed/Separate kitchen", "Semi-open kitchen",
                  "Modular kitchen", "Kitchenette only", "Shared communal kitchen"]

BED_SIZES = ["Single (Twin)", "Double (Full)", "Queen", "King", "Super King", "Bunk bed", "Sofa bed / Futon"]

INTERNET_TYPES = ["Fiber optic (500+ Mbps)", "Broadband (100–500 Mbps)", "Standard broadband (< 100 Mbps)",
                   "Mobile hotspot only", "Shared/public WiFi", "No internet at home"]


# ── Cost tables ────────────────────────────────────────────────────────────────

def _appliance_cost(appliance: str, financial_class: str) -> float:
    base = {
        "Television": (200, 4000),
        "Refrigerator": (300, 3000),
        "Washing machine": (250, 2500),
        "Dishwasher": (300, 2000),
        "Microwave": (50, 500),
        "Air conditioner": (300, 3000),
        "Oven / Range": (300, 5000),
        "Coffee machine": (30, 2000),
        "Blender": (20, 500),
        "Air fryer": (40, 300),
        "Robot vacuum": (100, 1500),
        "Dryer": (200, 1500),
        "Water purifier": (50, 800),
    }.get(appliance, (100, 1000))
    mult = {"Very Poor": 0.3, "Lower Middle Class": 0.5, "Middle Class": 0.8,
            "Upper Middle Class": 1.2, "Upper Class": 2.0, "Rich": 3.5,
            "Extremely Rich": 6.0, "Generational Wealth": 8.0}.get(financial_class, 1.0)
    return round(random.uniform(*base) * mult, 2)

def _tv_brand(financial_class: str) -> str:
    if financial_class in ["Very Poor", "Lower Middle Class"]:
        return random.choice(["TCL", "Hisense", "Skyworth", "Micromax", "VU", "Thomson"])
    elif financial_class in ["Middle Class", "Upper Middle Class"]:
        return random.choice(["Samsung", "LG", "Sony", "Xiaomi", "OnePlus", "Vizio"])
    else:
        return random.choice(["Samsung QLED", "LG OLED", "Sony Bravia", "Apple TV display", "Bang & Olufsen"])

def _bed_brand(financial_class: str) -> str:
    if financial_class in ["Very Poor", "Lower Middle Class"]:
        return random.choice(["Local store", "IKEA", "Walmart", "Amazon basics"])
    elif financial_class in ["Middle Class", "Upper Middle Class"]:
        return random.choice(["IKEA", "Ashley Furniture", "Casper", "Saatva", "Wayfair"])
    else:
        return random.choice(["Tempur-Pedic", "Hästens", "Vispring", "Savoir Beds", "Sleep Number"])

def _mattress_type() -> str:
    return random.choice(["Memory foam", "Spring / Innerspring", "Hybrid", "Latex", "Airbed", "Futon pad"])

def _sofa_type(financial_class: str) -> str:
    if financial_class in ["Very Poor", "Lower Middle Class"]:
        return random.choice(["Basic fabric sofa", "Second-hand sofa", "Floor cushions", "No sofa"])
    elif financial_class in ["Middle Class", "Upper Middle Class"]:
        return random.choice(["L-shaped sofa", "3-seater fabric", "Leather couch", "Sectional sofa"])
    else:
        return random.choice(["Designer leather sectional", "Custom upholstered", "Recliner suite", "Modular designer sofa"])


def _utility_bills(financial_class: str, home_size_sqft: int) -> dict:
    size_factor = home_size_sqft / 1000
    base_electricity = random.uniform(40, 120) * size_factor
    base_water = random.uniform(20, 60)
    base_gas = random.uniform(30, 80)
    base_internet = {"Very Poor": 0, "Lower Middle Class": 20, "Middle Class": 40,
                     "Upper Middle Class": 60, "Upper Class": 80, "Rich": 100,
                     "Extremely Rich": 150, "Generational Wealth": 150}.get(financial_class, 50)
    premium = {"Upper Class": 1.5, "Rich": 2.0, "Extremely Rich": 3.0, "Generational Wealth": 3.5}.get(financial_class, 1.0)
    return {
        "monthly_electricity_bill_usd": round(base_electricity * premium, 2),
        "monthly_water_bill_usd": round(base_water, 2),
        "monthly_gas_bill_usd": round(base_gas, 2),
        "monthly_internet_bill_usd": round(base_internet, 2),
        "total_monthly_utility_bill_usd": round((base_electricity + base_water + base_gas + base_internet) * premium, 2),
    }


def generate_home_deep(financial_class: str, age: int, living_situation: str,
                        children: int, personality: dict) -> dict:
    conscientiousness = personality["personality_conscientiousness"]
    openness          = personality["personality_openness"]

    # ── Home type driven by class ───────────────────────────────────────────────
    home_type_weights = {
        "Very Poor":           [5, 5, 5, 2, 1, 5, 3, 1, 0, 0, 0, 40, 15, 5, 5, 8],
        "Lower Middle Class":  [10, 20, 20, 8, 2, 8, 5, 2, 0, 0, 0, 12, 5, 3, 3, 2],
        "Middle Class":        [5, 15, 30, 20, 5, 5, 8, 4, 0, 0, 2, 2, 1, 1, 1, 1],
        "Upper Middle Class":  [1, 5, 15, 30, 15, 3, 10, 10, 2, 2, 5, 0, 0, 0, 1, 1],
        "Upper Class":         [0, 1, 5, 10, 15, 2, 10, 20, 15, 10, 10, 0, 0, 0, 1, 1],
        "Rich":                [0, 0, 2, 5, 8, 1, 5, 20, 25, 20, 12, 0, 0, 0, 1, 1],
        "Extremely Rich":      [0, 0, 0, 2, 3, 0, 2, 15, 35, 30, 10, 0, 0, 2, 0, 1],
        "Generational Wealth": [0, 0, 0, 1, 2, 0, 2, 15, 40, 25, 10, 0, 0, 5, 0, 0],
    }
    weights = home_type_weights.get(financial_class, home_type_weights["Middle Class"])
    home_type = random.choices(HOME_TYPES, weights=weights)[0]

    # ── BHK / Room count ────────────────────────────────────────────────────────
    bhk_map = {
        "Studio apartment": (0, 1), "1BHK apartment": (1, 1),
        "2BHK apartment": (2, 1), "3BHK apartment": (3, 2),
        "4BHK apartment": (4, 3), "Independent house (2BHK)": (2, 1),
        "Independent house (3BHK)": (3, 2), "Independent house (4BHK+)": (4, 3),
        "Villa": (4, 3), "Penthouse": (4, 3), "Condo": (2, 2),
        "Shared room / PG": (0, 0), "Mobile home / Trailer": (1, 1),
        "Farm / Rural property": (3, 2), "Townhouse": (3, 2), "Tiny home": (1, 1),
    }
    bedrooms, bathrooms = bhk_map.get(home_type, (2, 1))
    has_guest_room = bedrooms >= 3 and random.random() < 0.5
    has_study_room = bedrooms >= 3 and random.random() < 0.4
    has_home_office = random.random() < (0.3 + personality["tech_savviness"] * 0.2)
    has_garden     = home_type in ["Villa", "Farm / Rural property", "Independent house (3BHK)", "Independent house (4BHK+)"]
    has_balcony    = random.random() < 0.55
    has_garage     = home_type in ["Villa", "Independent house (4BHK+)", "Farm / Rural property"]

    # ── Size ────────────────────────────────────────────────────────────────────
    sqft_map = {
        "Studio apartment": (150, 400), "1BHK apartment": (350, 600),
        "2BHK apartment": (600, 1000), "3BHK apartment": (900, 1500),
        "4BHK apartment": (1200, 2200), "Independent house (2BHK)": (800, 1400),
        "Independent house (3BHK)": (1200, 2000), "Independent house (4BHK+)": (1800, 4000),
        "Villa": (3000, 10000), "Penthouse": (2500, 8000), "Condo": (700, 1500),
        "Shared room / PG": (80, 200), "Mobile home / Trailer": (200, 500),
        "Farm / Rural property": (2000, 10000), "Townhouse": (1000, 2000), "Tiny home": (100, 400),
    }
    sqft = random.randint(*sqft_map.get(home_type, (600, 1200)))

    # ── Windows ─────────────────────────────────────────────────────────────────
    num_windows = max(1, bedrooms * 2 + random.randint(2, 6))

    # ── Rent/Own + cost ──────────────────────────────────────────────────────────
    own_prob = {"Very Poor": 0.05, "Lower Middle Class": 0.20, "Middle Class": 0.45,
                "Upper Middle Class": 0.70, "Upper Class": 0.88, "Rich": 0.95,
                "Extremely Rich": 0.99, "Generational Wealth": 0.99}.get(financial_class, 0.4)
    rent_or_own = "Own" if random.random() < own_prob else "Rent"

    rent_cost_map = {
        "Very Poor": (50, 250), "Lower Middle Class": (150, 600),
        "Middle Class": (400, 1500), "Upper Middle Class": (1200, 4000),
        "Upper Class": (3000, 12000), "Rich": (8000, 40000),
        "Extremely Rich": (20000, 150000), "Generational Wealth": (0, 5000),
    }
    rl, rh = rent_cost_map.get(financial_class, (400, 1500))
    monthly_housing_cost = round(random.uniform(rl, rh), 2)
    mortgage_remaining_years = random.randint(0, 25) if rent_or_own == "Own" else 0

    # ── Furnishing level ────────────────────────────────────────────────────────
    furnish_level = random.choices(
        ["Bare / Unfurnished", "Basic (bed + table)", "Semi-furnished", "Fully furnished", "Luxury furnished"],
        weights=[
            max(1, 40 - {"Very Poor": 0, "Lower Middle Class": 10, "Middle Class": 20,
                          "Upper Middle Class": 30, "Upper Class": 35, "Rich": 38, "Extremely Rich": 39, "Generational Wealth": 39}.get(financial_class, 20)),
            20, 25,
            max(1, {"Very Poor": 2, "Lower Middle Class": 8, "Middle Class": 20,
                    "Upper Middle Class": 35, "Upper Class": 45, "Rich": 50, "Extremely Rich": 40, "Generational Wealth": 35}.get(financial_class, 20)),
            max(1, {"Very Poor": 0, "Lower Middle Class": 1, "Middle Class": 3,
                    "Upper Middle Class": 8, "Upper Class": 15, "Rich": 30, "Extremely Rich": 50, "Generational Wealth": 60}.get(financial_class, 5)),
        ]
    )[0]

    # ── TV ──────────────────────────────────────────────────────────────────────
    has_tv = random.random() < {"Very Poor": 0.55, "Lower Middle Class": 0.75, "Middle Class": 0.90,
                                 "Upper Middle Class": 0.97, "Upper Class": 0.99, "Rich": 1.0,
                                 "Extremely Rich": 1.0, "Generational Wealth": 1.0}.get(financial_class, 0.85)
    tv_brand = _tv_brand(financial_class) if has_tv else "None"
    tv_size_inches = random.choice([24, 32, 40, 43, 50, 55, 65, 75, 85, 98]) if has_tv else 0
    tv_type = random.choice(["LED", "OLED", "QLED", "AMOLED", "Plasma (old)"]) if has_tv else "None"
    tv_cost = _appliance_cost("Television", financial_class) if has_tv else 0
    num_tvs = (random.choices([1, 2, 3, 4], weights=[50, 30, 15, 5])[0]
               if has_tv and financial_class not in ["Very Poor", "Lower Middle Class"] else (1 if has_tv else 0))

    # ── Bedroom ─────────────────────────────────────────────────────────────────
    bed_size = random.choices(
        BED_SIZES,
        weights=[10, 15, 30, 30, 5, 5, 5]
        if financial_class not in ["Very Poor", "Lower Middle Class"]
        else [20, 30, 20, 10, 3, 10, 7]
    )[0]
    bed_brand = _bed_brand(financial_class)
    bed_cost = _appliance_cost("Refrigerator", financial_class) * 0.5  # proxy
    mattress_type = _mattress_type()
    mattress_cost = round(random.uniform(100, 5000) * {"Very Poor": 0.2, "Lower Middle Class": 0.4,
                                                         "Middle Class": 0.7, "Upper Middle Class": 1.2,
                                                         "Upper Class": 2.5, "Rich": 5.0,
                                                         "Extremely Rich": 10.0, "Generational Wealth": 15.0}.get(financial_class, 0.8), 2)
    has_wardrobe       = random.random() > 0.15
    wardrobe_style     = random.choice(["Built-in/Walk-in", "Freestanding", "Open shelving"]) if has_wardrobe else "None"
    has_air_conditioner = random.random() < {"Very Poor": 0.15, "Lower Middle Class": 0.30,
                                              "Middle Class": 0.55, "Upper Middle Class": 0.80,
                                              "Upper Class": 0.95, "Rich": 0.99,
                                              "Extremely Rich": 1.0, "Generational Wealth": 1.0}.get(financial_class, 0.55)
    ac_type = random.choice(["Split AC", "Window AC", "Central HVAC", "Portable AC"]) if has_air_conditioner else "None"
    ac_cost = _appliance_cost("Air conditioner", financial_class) if has_air_conditioner else 0

    # ── Kitchen ─────────────────────────────────────────────────────────────────
    kitchen_type = random.choices(
        KITCHEN_TYPES,
        weights=[20, 30, 15, 20, 10, 5]
        if financial_class not in ["Very Poor", "Lower Middle Class"]
        else [5, 30, 10, 5, 20, 30]
    )[0]

    has_fridge       = random.random() > 0.10
    fridge_cost      = _appliance_cost("Refrigerator", financial_class) if has_fridge else 0
    fridge_type      = random.choice(["Single door", "Double door", "French door", "Mini fridge", "Side-by-side"]) if has_fridge else "None"

    has_washing_machine = random.random() < {"Very Poor": 0.30, "Lower Middle Class": 0.55,
                                              "Middle Class": 0.80, "Upper Middle Class": 0.95,
                                              "Upper Class": 0.99, "Rich": 1.0,
                                              "Extremely Rich": 1.0, "Generational Wealth": 1.0}.get(financial_class, 0.75)
    washing_machine_type = random.choice(["Front load", "Top load", "Semi-automatic"]) if has_washing_machine else "None"
    washing_machine_cost = _appliance_cost("Washing machine", financial_class) if has_washing_machine else 0

    has_dishwasher   = random.random() < {"Very Poor": 0.02, "Lower Middle Class": 0.08,
                                           "Middle Class": 0.20, "Upper Middle Class": 0.50,
                                           "Upper Class": 0.80, "Rich": 0.95,
                                           "Extremely Rich": 0.99, "Generational Wealth": 0.99}.get(financial_class, 0.25)
    dishwasher_cost  = _appliance_cost("Dishwasher", financial_class) if has_dishwasher else 0

    has_microwave    = random.random() < 0.75
    microwave_cost   = _appliance_cost("Microwave", financial_class) if has_microwave else 0

    has_oven         = random.random() < {"Very Poor": 0.10, "Lower Middle Class": 0.25,
                                           "Middle Class": 0.50, "Upper Middle Class": 0.75,
                                           "Upper Class": 0.90, "Rich": 0.95,
                                           "Extremely Rich": 0.99, "Generational Wealth": 0.99}.get(financial_class, 0.50)
    oven_type        = random.choice(["Gas range", "Electric stove", "Induction cooktop", "Built-in oven"]) if has_oven else "None"
    oven_cost        = _appliance_cost("Oven / Range", financial_class) if has_oven else 0

    has_coffee_machine = random.random() < {"Very Poor": 0.05, "Lower Middle Class": 0.15,
                                             "Middle Class": 0.40, "Upper Middle Class": 0.65,
                                             "Upper Class": 0.85, "Rich": 0.95,
                                             "Extremely Rich": 0.99, "Generational Wealth": 0.99}.get(financial_class, 0.40)
    coffee_machine_type = random.choice(["Drip coffee maker", "Espresso machine", "Pod machine (Nespresso/Keurig)",
                                          "French press", "Percolator"]) if has_coffee_machine else "None"
    coffee_machine_cost = _appliance_cost("Coffee machine", financial_class) if has_coffee_machine else 0

    has_air_fryer    = random.random() < 0.45
    has_robot_vacuum = random.random() < {"Very Poor": 0.01, "Lower Middle Class": 0.05,
                                           "Middle Class": 0.15, "Upper Middle Class": 0.35,
                                           "Upper Class": 0.60, "Rich": 0.85,
                                           "Extremely Rich": 0.95, "Generational Wealth": 0.97}.get(financial_class, 0.15)
    robot_vacuum_cost = _appliance_cost("Robot vacuum", financial_class) if has_robot_vacuum else 0

    has_water_purifier = random.random() < 0.50
    water_purifier_cost = _appliance_cost("Water purifier", financial_class) if has_water_purifier else 0

    # ── Sofa ─────────────────────────────────────────────────────────────────────
    sofa_type = _sofa_type(financial_class)
    sofa_cost = round(random.uniform(100, 10000) * {"Very Poor": 0.2, "Lower Middle Class": 0.4,
                                                      "Middle Class": 0.8, "Upper Middle Class": 1.5,
                                                      "Upper Class": 3.0, "Rich": 6.0,
                                                      "Extremely Rich": 12.0, "Generational Wealth": 20.0}.get(financial_class, 1.0), 2)

    # ── Cleanliness ────────────────────────────────────────────────────────────
    cleanliness_freq = random.choices(
        ["Daily", "Every 2–3 days", "Weekly", "Bi-weekly", "Monthly", "Rarely"],
        weights=[
            conscientiousness * 25,
            conscientiousness * 20,
            25, 15,
            max(1, (1 - conscientiousness) * 10),
            max(1, (1 - conscientiousness) * 5)
        ]
    )[0]
    has_maid_or_cleaner = random.random() < {"Very Poor": 0.0, "Lower Middle Class": 0.05,
                                              "Middle Class": 0.10, "Upper Middle Class": 0.30,
                                              "Upper Class": 0.65, "Rich": 0.90,
                                              "Extremely Rich": 0.99, "Generational Wealth": 0.99}.get(financial_class, 0.10)
    cleaner_visits_per_week = random.choices([1, 2, 3, 5, 7], weights=[30, 30, 20, 15, 5])[0] if has_maid_or_cleaner else 0
    cleaner_monthly_cost    = round(cleaner_visits_per_week * 4 * random.uniform(15, 80), 2) if has_maid_or_cleaner else 0

    # ── Shared occupants ───────────────────────────────────────────────────────
    if "dormitory" in living_situation.lower() or "roommates" in living_situation.lower():
        shared_with = random.randint(1, 5)
    elif living_situation in ["With family (parents)", "Multi-generational household"]:
        shared_with = random.randint(2, 7)
    else:
        shared_with = 0

    # ── Internet ───────────────────────────────────────────────────────────────
    internet_type = random.choices(
        INTERNET_TYPES,
        weights=[
            max(1, personality["tech_savviness"] * 20 + {"Upper Class": 10, "Rich": 15, "Extremely Rich": 20}.get(financial_class, 0)),
            25, 25, 10, 5,
            max(1, 15 - personality["tech_savviness"] * 10)
        ]
    )[0]
    internet_speed_mbps = {
        "Fiber optic (500+ Mbps)": random.randint(500, 2000),
        "Broadband (100–500 Mbps)": random.randint(100, 499),
        "Standard broadband (< 100 Mbps)": random.randint(10, 99),
        "Mobile hotspot only": random.randint(5, 50),
        "Shared/public WiFi": random.randint(2, 20),
        "No internet at home": 0,
    }.get(internet_type, 50)

    # ── Utilities ─────────────────────────────────────────────────────────────
    utils = _utility_bills(financial_class, sqft)

    # ── Security ──────────────────────────────────────────────────────────────
    has_security_camera = random.random() < {"Very Poor": 0.03, "Lower Middle Class": 0.10,
                                              "Middle Class": 0.25, "Upper Middle Class": 0.50,
                                              "Upper Class": 0.75, "Rich": 0.90,
                                              "Extremely Rich": 0.97, "Generational Wealth": 0.99}.get(financial_class, 0.25)
    has_alarm_system = random.random() < {"Very Poor": 0.02, "Lower Middle Class": 0.08,
                                           "Middle Class": 0.20, "Upper Middle Class": 0.45,
                                           "Upper Class": 0.70, "Rich": 0.90,
                                           "Extremely Rich": 0.97, "Generational Wealth": 0.99}.get(financial_class, 0.20)

    # ── Decor ─────────────────────────────────────────────────────────────────
    decor_style = random.choices(
        DECOR_STYLES,
        weights=[
            personality["personality_conscientiousness"] * 12,
            10, personality["personality_openness"] * 8,
            5, personality["personality_openness"] * 8,
            10, 8, 5, 6, 6, 5, 15
        ]
    )[0]
    has_art_on_walls = random.random() < (openness * 0.6)
    has_indoor_plants = random.random() < (openness * 0.5 + conscientiousness * 0.2)
    has_library_or_bookshelf = random.random() < (personality["curiosity_score"] * 0.6)

    # ── Total estimated home value ─────────────────────────────────────────────
    appliance_total = sum(filter(None, [
        tv_cost, fridge_cost, washing_machine_cost, dishwasher_cost,
        microwave_cost, oven_cost, coffee_machine_cost, robot_vacuum_cost,
        water_purifier_cost, bed_cost, mattress_cost, sofa_cost, ac_cost,
    ]))

    return {
        # Layout
        "home_type": home_type,
        "home_bedrooms": bedrooms,
        "home_bathrooms": bathrooms,
        "home_has_guest_room": has_guest_room,
        "home_has_study_room": has_study_room,
        "home_has_home_office": has_home_office,
        "home_has_garden": has_garden,
        "home_has_balcony": has_balcony,
        "home_has_garage": has_garage,
        "home_size_sqft": sqft,
        "home_number_of_windows": num_windows,
        "home_neighborhood_type": random.choice(NEIGHBORHOOD_TYPES),
        "home_city_tier": random.choice(["Tier 1 (Megacity)", "Tier 2 (Major city)", "Tier 3 (Small city)", "Rural"]),

        # Ownership & Cost
        "home_rent_or_own": rent_or_own,
        "home_monthly_cost_usd": monthly_housing_cost,
        "home_mortgage_remaining_years": mortgage_remaining_years,
        "home_shared_with_n_people": shared_with,
        "home_furnishing_level": furnish_level,
        "home_decor_style": decor_style,
        "home_has_art_on_walls": has_art_on_walls,
        "home_has_indoor_plants": has_indoor_plants,
        "home_has_library_or_bookshelf": has_library_or_bookshelf,

        # Security
        "home_has_security_camera": has_security_camera,
        "home_has_alarm_system": has_alarm_system,

        # Cleanliness
        "home_cleaning_frequency": cleanliness_freq,
        "home_has_maid_or_cleaner": has_maid_or_cleaner,
        "home_cleaner_visits_per_week": cleaner_visits_per_week,
        "home_cleaner_monthly_cost_usd": cleaner_monthly_cost,
        "home_tidiness_self_rated": round(random.gauss(conscientiousness * 8 + 2, 1.2), 1),

        # Internet
        "home_internet_type": internet_type,
        "home_internet_speed_mbps": internet_speed_mbps,

        # Utilities
        **utils,

        # TV
        "home_has_tv": has_tv,
        "home_number_of_tvs": num_tvs,
        "home_tv_brand": tv_brand,
        "home_tv_size_inches": tv_size_inches,
        "home_tv_type": tv_type,
        "home_tv_cost_usd": tv_cost,

        # Bedroom
        "home_bed_size": bed_size,
        "home_bed_brand": bed_brand,
        "home_bed_cost_usd": round(bed_cost, 2),
        "home_mattress_type": mattress_type,
        "home_mattress_cost_usd": mattress_cost,
        "home_has_wardrobe": has_wardrobe,
        "home_wardrobe_style": wardrobe_style,
        "home_has_air_conditioner": has_air_conditioner,
        "home_ac_type": ac_type,
        "home_ac_cost_usd": round(ac_cost, 2),

        # Kitchen
        "home_kitchen_type": kitchen_type,
        "home_has_refrigerator": has_fridge,
        "home_fridge_type": fridge_type,
        "home_fridge_cost_usd": round(fridge_cost, 2),
        "home_has_washing_machine": has_washing_machine,
        "home_washing_machine_type": washing_machine_type,
        "home_washing_machine_cost_usd": round(washing_machine_cost, 2),
        "home_has_dishwasher": has_dishwasher,
        "home_dishwasher_cost_usd": round(dishwasher_cost, 2),
        "home_has_microwave": has_microwave,
        "home_microwave_cost_usd": round(microwave_cost, 2),
        "home_has_oven": has_oven,
        "home_oven_type": oven_type,
        "home_oven_cost_usd": round(oven_cost, 2),
        "home_has_coffee_machine": has_coffee_machine,
        "home_coffee_machine_type": coffee_machine_type,
        "home_coffee_machine_cost_usd": round(coffee_machine_cost, 2),
        "home_has_air_fryer": has_air_fryer,
        "home_has_robot_vacuum": has_robot_vacuum,
        "home_robot_vacuum_cost_usd": round(robot_vacuum_cost, 2),
        "home_has_water_purifier": has_water_purifier,
        "home_water_purifier_cost_usd": round(water_purifier_cost, 2),
        "home_sofa_type": sofa_type,
        "home_sofa_cost_usd": round(sofa_cost, 2),

        # Total
        "home_total_appliance_value_usd": round(appliance_total, 2),
    }