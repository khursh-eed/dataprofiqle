"""
VEHICLE & TRANSPORT — DEEP DOMAIN
Car ownership details: make/model/year/cost/loan/insurance/fuel type,
driving behaviour, accidents, commute patterns, public transport habits,
aviation & ride-sharing spend.
"""
import random

CAR_BRANDS_BY_CLASS = {
    "Very Poor":           ["Tata Nano","Old Maruti","Datsun","Second-hand Toyota Corolla","No car"],
    "Lower Middle Class":  ["Maruti Suzuki","Hyundai i10","Honda Fit","Toyota Yaris","Kia Picanto","Dacia Sandero"],
    "Middle Class":        ["Toyota Corolla","Honda Civic","Hyundai Elantra","Volkswagen Polo",
                             "Ford Focus","Nissan Sentra","Kia Forte"],
    "Upper Middle Class":  ["Toyota Camry","Honda Accord","BMW 3-Series","Audi A4",
                             "Mercedes C-Class","Volkswagen Passat","Mazda CX-5","Tesla Model 3"],
    "Upper Class":         ["BMW 5-Series","Mercedes E-Class","Audi A6","Lexus ES",
                             "Volvo XC90","Tesla Model S","Cadillac CT5","Land Rover Discovery"],
    "Rich":                ["BMW 7-Series","Mercedes S-Class","Porsche Cayenne","Range Rover",
                             "Tesla Model X","Maserati Ghibli","Ferrari Roma","Lamborghini Urus"],
    "Extremely Rich":      ["Ferrari","Lamborghini","Bentley Continental","Rolls-Royce Ghost",
                             "Bugatti Chiron","Koenigsegg","McLaren","Pagani"],
    "Generational Wealth": ["Rolls-Royce Phantom","Bentley Mulsanne","Ferrari LaFerrari",
                             "Classic car collection","Multiple luxury vehicles"],
}

FUEL_TYPES = ["Petrol/Gasoline","Diesel","Hybrid","Fully electric","Plug-in hybrid","CNG/LPG"]
TRANSMISSION = ["Automatic","Manual","CVT","Semi-automatic"]
CAR_COLORS   = ["White","Black","Silver","Grey","Blue","Red","Green","Brown","Gold","Orange"]

def generate_vehicle(financial_class: str, age: int, personality: dict,
                     has_car: bool) -> dict:
    if not has_car or age < 17:
        return {
            "owns_vehicle": False,
            "number_of_vehicles": 0,
            "primary_vehicle_make_model": "None",
            "primary_vehicle_year": "N/A",
            "primary_vehicle_purchase_price_usd": 0,
            "primary_vehicle_current_value_usd": 0,
            "vehicle_fuel_type": "N/A",
            "vehicle_transmission": "N/A",
            "vehicle_color": "N/A",
            "vehicle_mileage_km": 0,
            "vehicle_has_loan": False,
            "vehicle_loan_monthly_payment_usd": 0,
            "vehicle_loan_remaining_months": 0,
            "vehicle_insurance_type": "N/A",
            "vehicle_insurance_monthly_usd": 0,
            "vehicle_monthly_fuel_cost_usd": 0,
            "vehicle_monthly_maintenance_cost_usd": 0,
            "vehicle_total_monthly_cost_usd": 0,
            "driver_years_of_experience": 0,
            "driving_style": "N/A",
            "accidents_lifetime": 0,
            "traffic_violations_lifetime": 0,
            "has_drivers_license": age >= 17 and random.random() > 0.1,
            "uses_rideshare_weekly_trips": random.randint(0, 5),
            "monthly_rideshare_spend_usd": 0,
            "uses_public_transport": random.choices(["Never","Occasionally","Often","Daily"],
                                                     weights=[20,25,30,25])[0],
            "monthly_public_transport_spend_usd": round(random.uniform(0, 100), 2),
            "has_bicycle": random.random() < 0.3,
            "has_electric_scooter": random.random() < 0.1,
            "prefers_eco_transport": random.random() < 0.35,
            "avg_annual_km_driven": 0,
        }

    brand_pool = CAR_BRANDS_BY_CLASS.get(financial_class, ["Toyota Corolla"])
    make_model = random.choice([b for b in brand_pool if b != "No car"] or ["Toyota Corolla"])

    current_year = 2025
    if financial_class in ["Very Poor","Lower Middle Class"]:
        mfg_year = random.randint(2000, 2018)
    elif financial_class in ["Middle Class","Upper Middle Class"]:
        mfg_year = random.randint(2010, 2023)
    else:
        mfg_year = random.randint(2019, 2025)

    age_of_car = current_year - mfg_year

    purchase_price_map = {
        "Very Poor":           (500,   5_000),
        "Lower Middle Class":  (3_000, 15_000),
        "Middle Class":        (10_000, 35_000),
        "Upper Middle Class":  (25_000, 65_000),
        "Upper Class":         (55_000, 120_000),
        "Rich":                (100_000, 350_000),
        "Extremely Rich":      (250_000, 2_000_000),
        "Generational Wealth": (300_000, 5_000_000),
    }
    pp_lo, pp_hi = purchase_price_map.get(financial_class, (10_000, 30_000))
    purchase_price = random.randint(pp_lo, pp_hi)
    depreciation_rate = 0.15
    current_value = round(purchase_price * ((1 - depreciation_rate) ** age_of_car), 2)

    fuel_type = random.choices(FUEL_TYPES,
                                weights=[40,15,15,15,10,5])[0]
    transmission = random.choices(TRANSMISSION, weights=[55,30,10,5])[0]
    color = random.choice(CAR_COLORS)
    mileage_km = age_of_car * random.randint(8_000, 25_000)

    # Loan
    has_loan = random.random() < {"Very Poor":0.70,"Lower Middle Class":0.65,"Middle Class":0.55,
                                   "Upper Middle Class":0.40,"Upper Class":0.25,"Rich":0.15,
                                   "Extremely Rich":0.05,"Generational Wealth":0.02}.get(financial_class,0.45)
    loan_remaining_months = random.randint(6,60) if has_loan else 0
    loan_monthly = round(purchase_price * 0.02 * random.uniform(0.8,1.2), 2) if has_loan else 0

    # Insurance
    ins_type = random.choices(["Third party only","Comprehensive","Full coverage + extras"],
                               weights=[30,45,25])[0]
    ins_monthly = round(random.uniform(30, 400) *
                         {"Very Poor":0.5,"Lower Middle Class":0.7,"Middle Class":1.0,
                          "Upper Middle Class":1.3,"Upper Class":2.0,"Rich":3.5,
                          "Extremely Rich":6.0,"Generational Wealth":8.0}.get(financial_class,1.0), 2)

    # Fuel & maintenance
    fuel_cost = round(random.gauss(150, 50), 2) if fuel_type not in ["Fully electric"] else round(random.gauss(40, 15), 2)
    maintenance_cost = round(random.gauss(80 + age_of_car*5, 30), 2)
    total_monthly_vehicle = round(loan_monthly + ins_monthly + fuel_cost + maintenance_cost, 2)

    # Driving behaviour
    yoe = max(0, age - random.randint(17, 20))
    driving_style = random.choices(["Cautious / slow","Normal / average","Assertive","Aggressive / fast","Eco-driver"],
                                    weights=[20,40,20,10,10])[0]
    accidents = random.choices([0,1,2,3,4], weights=[60,22,10,5,3])[0]
    violations = random.choices([0,1,2,3,5], weights=[55,25,12,5,3])[0]

    num_vehicles = random.choices([1,2,3,4,5],
                                   weights=[55,25,12,5,3])[0] if financial_class in ["Upper Class","Rich","Extremely Rich","Generational Wealth"] else 1

    rideshare_trips = random.choices([0,1,2,3,5,7,14], weights=[30,20,20,15,8,5,2])[0]
    rideshare_spend = round(rideshare_trips * random.uniform(8,30), 2)

    pt_spend = round(random.uniform(0,150), 2)
    pt_use = random.choices(["Never","Occasionally","Often","Daily"], weights=[40,25,20,15])[0]

    annual_km = age_of_car * random.randint(8_000, 25_000) // max(1, age_of_car)

    return {
        "owns_vehicle": True,
        "number_of_vehicles": num_vehicles,
        "primary_vehicle_make_model": make_model,
        "primary_vehicle_year": mfg_year,
        "primary_vehicle_purchase_price_usd": purchase_price,
        "primary_vehicle_current_value_usd": current_value,
        "vehicle_fuel_type": fuel_type,
        "vehicle_transmission": transmission,
        "vehicle_color": color,
        "vehicle_mileage_km": mileage_km,
        "vehicle_has_loan": has_loan,
        "vehicle_loan_monthly_payment_usd": loan_monthly,
        "vehicle_loan_remaining_months": loan_remaining_months,
        "vehicle_insurance_type": ins_type,
        "vehicle_insurance_monthly_usd": ins_monthly,
        "vehicle_monthly_fuel_cost_usd": fuel_cost,
        "vehicle_monthly_maintenance_cost_usd": maintenance_cost,
        "vehicle_total_monthly_cost_usd": total_monthly_vehicle,
        "driver_years_of_experience": yoe,
        "driving_style": driving_style,
        "accidents_lifetime": accidents,
        "traffic_violations_lifetime": violations,
        "has_drivers_license": True,
        "uses_rideshare_weekly_trips": rideshare_trips,
        "monthly_rideshare_spend_usd": rideshare_spend,
        "uses_public_transport": pt_use,
        "monthly_public_transport_spend_usd": pt_spend,
        "has_bicycle": random.random() < 0.35,
        "has_electric_scooter": random.random() < 0.12,
        "prefers_eco_transport": random.random() < (personality["personality_openness"]*0.4),
        "avg_annual_km_driven": annual_km,
    }