"""
DIGITAL BEHAVIOR, MOBILITY, FINANCIAL BEHAVIOR, ENVIRONMENT & MISC DOMAINS
"""

import random


# ── DIGITAL & TECH BEHAVIOR ─────────────────────────────────────────────────────

DEVICES = ["iPhone", "Android phone", "Windows PC", "Mac", "iPad/Tablet", "Smart TV", "Smart watch", "Smart home devices", "E-reader", "Gaming console", "Linux PC"]
BROWSERS = ["Chrome", "Safari", "Firefox", "Edge", "Brave", "Opera"]
OS_TYPES = ["iOS", "Android", "Windows", "macOS", "Linux"]
AI_TOOLS = ["ChatGPT", "Claude", "Gemini", "Copilot", "Midjourney", "Sora", "Perplexity", "None"]

def generate_digital(age: int, personality: dict, financial_class: str) -> dict:
    tech_savviness = personality["tech_savviness"]
    conscientiousness = personality["personality_conscientiousness"]

    n_devices = random.choices([1, 2, 3, 4, 5, 6], weights=[
        max(1, 30 - tech_savviness * 20),
        25,
        20,
        max(1, tech_savviness * 20),
        max(1, tech_savviness * 10),
        max(1, tech_savviness * 5),
    ])[0]
    devices_owned = random.sample(DEVICES, min(n_devices, len(DEVICES)))

    primary_browser = random.choices(BROWSERS, weights=[45, 20, 10, 8, 10, 7])[0]
    if tech_savviness > 0.8: primary_browser = random.choice(["Firefox", "Brave", "Chrome"])

    primary_os = random.choices(OS_TYPES, weights=[20, 35, 25, 15, 5])[0]
    if financial_class in ["Rich", "Extremely Rich", "Generational Wealth"]:
        primary_os = random.choices(OS_TYPES, weights=[35, 15, 20, 28, 2])[0]

    uses_vpn = random.random() < (tech_savviness * 0.4 + conscientiousness * 0.2)
    uses_adblocker = random.random() < (tech_savviness * 0.5)

    uses_ai_tools = random.random() < (0.1 + tech_savviness * 0.5 + (0.2 if age < 40 else 0))
    ai_tools_used = random.sample(AI_TOOLS[:-1], k=random.randint(1, 3)) if uses_ai_tools else ["None"]

    cloud_storage = random.choices(["Google Drive", "iCloud", "OneDrive", "Dropbox", "None"], weights=[35, 25, 20, 10, 10])[0]

    cyber_awareness = random.choices(
        ["Very high (uses 2FA, password manager)", "High (mostly careful)", "Medium", "Low (reuses passwords)", "Very Low"],
        weights=[tech_savviness * 25, 25, 25, max(1, (1 - tech_savviness) * 20), max(1, (1 - tech_savviness) * 10)]
    )[0]

    return {
        "devices_owned": "; ".join(devices_owned),
        "primary_smartphone_os": primary_os,
        "primary_browser": primary_browser,
        "uses_vpn": uses_vpn,
        "uses_adblocker": uses_adblocker,
        "uses_ai_tools": uses_ai_tools,
        "ai_tools_used": "; ".join(ai_tools_used),
        "cloud_storage_provider": cloud_storage,
        "cybersecurity_awareness": cyber_awareness,
        "online_banking_user": random.random() < (tech_savviness * 0.7 + 0.2),
        "data_privacy_concern": random.choices(["Very concerned", "Somewhat", "Neutral", "Not concerned"], weights=[25, 30, 25, 20])[0],
        "daily_app_opens": random.choices([5, 10, 20, 50, 100, 200], weights=[5, 15, 30, 30, 15, 5])[0],
        "monthly_data_usage_gb": round(random.gauss(15 + tech_savviness * 30, 8), 1),
        "smart_home_devices": random.choices(["None", "1–2", "3–5", "6+"], weights=[
            50 - tech_savviness * 20,
            25,
            max(1, tech_savviness * 15),
            max(1, tech_savviness * 10),
        ])[0],
    }


# ── MOBILITY & TRANSPORT ───────────────────────────────────────────────────────

TRANSPORT_MODES = ["Personal car", "Public transport", "Rideshare (Uber/Lyft)", "Bicycle", "Walking", "Motorcycle", "Electric scooter", "Mixed"]

def generate_mobility(age: int, financial_class: str, personality: dict, country: str) -> dict:
    has_car = financial_class not in ["Very Poor", "Lower Middle Class"] or random.random() < 0.3

    mode_map = {
        "Very Poor":           ["Public transport", "Walking", "Bicycle", "Mixed"],
        "Lower Middle Class":  ["Public transport", "Bicycle", "Walking", "Personal car", "Rideshare (Uber/Lyft)"],
        "Middle Class":        ["Personal car", "Public transport", "Rideshare (Uber/Lyft)", "Mixed"],
        "Upper Middle Class":  ["Personal car", "Rideshare (Uber/Lyft)", "Mixed"],
        "Upper Class":         ["Personal car", "Rideshare (Uber/Lyft)"],
        "Rich":                ["Personal car", "Rideshare (Uber/Lyft)"],
        "Extremely Rich":      ["Personal car", "Private driver"],
        "Generational Wealth": ["Personal car", "Private driver"],
    }
    primary_transport = random.choice(mode_map.get(financial_class, ["Personal car"]))

    return {
        "primary_transport_mode": primary_transport,
        "owns_vehicle": has_car,
        "uses_public_transport_monthly": random.choices(["Never", "Rarely", "Sometimes", "Often", "Daily"], weights=[20, 20, 20, 20, 20])[0],
        "commute_preference": random.choice(["Drive alone", "Carpool", "Public transit", "Walk/Bike", "Work from home"]),
        "has_drivers_license": random.random() > 0.1 if age > 17 else False,
        "miles_driven_monthly": random.choices([0, 100, 500, 1000, 2000, 5000], weights=[10, 10, 25, 30, 15, 5])[0] if has_car else 0,
        "uses_rideshare_weekly": random.choices([0, 1, 2, 5, 10], weights=[40, 25, 20, 10, 5])[0],
        "eco_friendly_transport": random.random() < (personality["openness_score"] if "openness_score" in personality else personality["personality_openness"] * 0.4),
    }


# ── ENVIRONMENTAL ATTITUDES ────────────────────────────────────────────────────

def generate_environment(personality: dict, age: int, financial_class: str) -> dict:
    openness = personality["personality_openness"]
    conscientiousness = personality["personality_conscientiousness"]

    eco_concern = round(min(10, max(1, random.gauss(
        4 + openness * 4 + conscientiousness * 2 - (age / 150), 1.2
    ))), 1)

    return {
        "eco_consciousness_score": eco_concern,
        "recycles_regularly": random.random() < (eco_concern / 10 * 0.8),
        "buys_eco_products": random.random() < (eco_concern / 10 * 0.6),
        "reduces_plastic_use": random.random() < (eco_concern / 10 * 0.7),
        "follows_climate_news": random.random() < (openness * 0.5),
        "vegan_for_environment": random.random() < (eco_concern / 10 * 0.15),
        "carbon_footprint_awareness": random.choices(["High", "Medium", "Low", "None"], weights=[
            max(1, eco_concern * 8),
            25, 25, max(1, (10 - eco_concern) * 5)
        ])[0],
        "uses_reusable_bags": random.random() < (eco_concern / 10 * 0.75),
        "interested_in_solar_energy": random.random() < (eco_concern / 10 * 0.4 + (0.2 if financial_class in ["Upper Class", "Rich", "Extremely Rich", "Generational Wealth"] else 0)),
        "participates_in_activism": random.random() < (eco_concern / 10 * 0.15),
    }


# ── FAMILY & PARENTING ─────────────────────────────────────────────────────────

PARENTING_STYLES = ["Authoritative", "Permissive", "Helicopter parent", "Free-range", "Authoritarian", "Attachment parenting", "N/A"]

def generate_family_parenting(age: int, children: int, personality: dict, relationship: str) -> dict:
    if children == 0:
        return {
            "parenting_style": "N/A",
            "spends_quality_time_with_kids_hr_day": 0,
            "children_in_private_school": False,
            "wants_more_children": random.choices(["Yes", "No", "Undecided"], weights=[30, 40, 30])[0] if age < 40 else "No",
            "plans_to_have_children": random.choices(["Yes", "No", "Undecided"], weights=[35, 35, 30])[0] if age < 35 else "No",
            "eldercare_responsibility": random.random() < (0.1 + (0.3 if age > 40 else 0)),
            "family_closeness_score": round(random.uniform(1, 10), 1),
        }

    agreeableness = personality["personality_agreeableness"]
    conscientiousness = personality["personality_conscientiousness"]
    parenting_style = random.choices(
        PARENTING_STYLES[:-1],
        weights=[agreeableness * 30, agreeableness * 20, conscientiousness * 20, personality["personality_openness"] * 20, (1 - agreeableness) * 15, conscientiousness * 15]
    )[0]

    return {
        "parenting_style": parenting_style,
        "spends_quality_time_with_kids_hr_day": round(random.gauss(2.5, 1), 1),
        "children_in_private_school": random.random() < {"Very Poor": 0.01, "Lower Middle Class": 0.05, "Middle Class": 0.2,
                                                          "Upper Middle Class": 0.5, "Upper Class": 0.8, "Rich": 0.95,
                                                          "Extremely Rich": 0.98, "Generational Wealth": 0.99}.get("Middle Class", 0.2),
        "wants_more_children": random.choices(["Yes", "No", "Undecided"], weights=[20, 55, 25])[0],
        "plans_to_have_children": "Already has",
        "eldercare_responsibility": random.random() < (0.15 + (0.35 if age > 40 else 0)),
        "family_closeness_score": round(random.gauss(7, 1.5), 1),
    }


# ── HOBBIES & LEISURE ──────────────────────────────────────────────────────────

ALL_HOBBIES = [
    "Cooking", "Gardening", "Photography", "Painting / Drawing", "Writing", "Playing music",
    "Hiking", "Cycling", "Swimming", "Yoga", "Meditation", "Dancing", "Pottery",
    "Gaming (video)", "Board games", "Chess", "Bird watching", "Astronomy", "Coding / Programming",
    "Woodworking", "Knitting / Crochet", "Reading", "Traveling", "Volunteering",
    "Wine tasting", "Beer brewing", "Fishing", "Hunting", "Rock climbing", "Surfing",
    "Skateboarding", "Car modification", "DIY home projects", "Watching sports",
    "Collecting (stamps/coins/art)", "Singing", "Stand-up comedy", "Podcast creation",
]

def generate_hobbies(personality: dict, age: int, financial_class: str) -> dict:
    openness = personality["personality_openness"]
    extraversion = personality["personality_extraversion"]

    n = random.choices([1, 2, 3, 4, 5, 6, 8], weights=[5, 15, 25, 25, 15, 10, 5])[0]
    hobbies = random.sample(ALL_HOBBIES, min(n, len(ALL_HOBBIES)))

    # Age-appropriate culling
    if age > 60:
        hobbies = [h for h in hobbies if h not in ["Skateboarding", "Surfing", "Rock climbing"]]
        hobbies = hobbies or ["Gardening", "Reading", "Walking"]

    leisure_spend = {
        "Very Poor": (5, 30), "Lower Middle Class": (20, 100),
        "Middle Class": (50, 300), "Upper Middle Class": (200, 800),
        "Upper Class": (500, 3000), "Rich": (1000, 10000),
        "Extremely Rich": (3000, 50000), "Generational Wealth": (5000, 100000),
    }.get(financial_class, (50, 300))

    return {
        "hobbies": "; ".join(hobbies),
        "number_of_hobbies": len(hobbies),
        "monthly_leisure_spend_usd": round(random.uniform(*leisure_spend), 2),
        "watches_sports": random.choices(["Yes", "No", "Occasionally"], weights=[40, 35, 25])[0],
        "favorite_sport": random.choice(["Football/Soccer", "Cricket", "Basketball", "Tennis", "Baseball", "Rugby", "F1", "Golf", "MMA", "None"]),
        "outdoor_preference": random.random() < (personality["adventure_seeking"] * 0.7 + openness * 0.2),
        "attends_concerts_or_shows": random.random() < (0.2 + extraversion * 0.3),
        "collects_something": random.random() < 0.2,
        "volunteers_regularly": random.random() < (personality["generosity_score"] * 0.35),
    }