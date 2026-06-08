"""
MULTI-DOMAIN MODULE
Covers: Social behavior, Communication style, Travel behavior, Food & Dining,
        Work & Productivity, Education level details.
"""

import random


# ── SOCIAL INTERACTION ─────────────────────────────────────────────────────────

SOCIAL_CIRCLE_SIZES = ["Loner (0–2 close friends)", "Small (3–5)", "Medium (6–15)", "Large (16–30)", "Very large (30+)"]
SOCIAL_ACTIVITY_TYPES = ["House parties", "Bar hopping", "Dining out", "Coffee meetups", "Sports / gym with friends", "Online socializing", "Book club", "Religious gatherings", "Community events", "Networking events"]
CONFLICT_RESOLUTION = ["Talk it out calmly", "Avoid confrontation", "Argue loudly", "Seek mediation", "Bottle it up"]

def generate_social(age: int, personality: dict, relationship: str) -> dict:
    extraversion = personality["personality_extraversion"]
    agreeableness = personality["personality_agreeableness"]
    neuroticism = personality["personality_neuroticism"]

    circle_size = random.choices(SOCIAL_CIRCLE_SIZES, weights=[
        max(1, (1 - extraversion) * 30 + neuroticism * 20),
        max(1, 25),
        max(1, extraversion * 30),
        max(1, extraversion * 20),
        max(1, extraversion * 10),
    ])[0]

    loneliness_score = round(min(10, max(1, random.gauss(
        8 - extraversion * 4 - agreeableness * 2 + neuroticism * 2 + (2 if relationship == "Single" else 0), 1
    ))), 1)

    has_mentor = random.random() < (0.2 + personality["ambition_score"] * 0.3)
    is_mentor = random.random() < (0.1 + personality["generosity_score"] * 0.2) if age > 30 else False

    social_activities = random.sample(SOCIAL_ACTIVITY_TYPES, k=random.randint(1, 4))

    return {
        "social_circle_size": circle_size,
        "social_activity_types": "; ".join(social_activities),
        "loneliness_score": loneliness_score,
        "has_mentor": has_mentor,
        "is_mentor": is_mentor,
        "makes_new_friends_easily": random.random() < extraversion * 0.8,
        "keeps_in_touch_with_family": random.choices(["Always", "Often", "Sometimes", "Rarely"], weights=[30, 30, 25, 15])[0],
        "social_anxiety": random.random() < (neuroticism * 0.4),
        "conflict_resolution_style": random.choice(CONFLICT_RESOLUTION),
        "prefers_online_vs_in_person": random.choices(["Online", "In-person", "Both equally"], weights=[20, 40, 40])[0],
    }


# ── COMMUNICATION STYLE ─────────────────────────────────────────────────────────

COMM_CHANNELS = ["WhatsApp", "iMessage", "SMS", "Email", "Phone calls", "Video calls", "Social DMs", "In-person"]
COMM_STYLES = ["Formal", "Casual", "Blunt", "Diplomatic", "Passive", "Assertive", "Over-sharer", "Reserved"]
EMAIL_RESPONSE_TIMES = ["Within the hour", "Same day", "Within 24 hrs", "Within a week", "Rarely"]

def generate_communication(age: int, personality: dict) -> dict:
    extraversion = personality["personality_extraversion"]
    agreeableness = personality["personality_agreeableness"]
    conscientiousness = personality["personality_conscientiousness"]

    primary_channel = random.choice(COMM_CHANNELS)
    if age < 25: primary_channel = random.choice(["WhatsApp", "iMessage", "Social DMs"])
    if age > 60: primary_channel = random.choice(["Phone calls", "In-person", "Email"])

    comm_style = random.choices(COMM_STYLES, weights=[
        conscientiousness * 15,
        extraversion * 20,
        (1 - agreeableness) * 15,
        agreeableness * 20,
        (1 - extraversion) * 10,
        extraversion * 15,
        extraversion * 10,
        (1 - extraversion) * 10,
    ])[0]

    email_resp = random.choices(EMAIL_RESPONSE_TIMES, weights=[
        conscientiousness * 35,
        conscientiousness * 30,
        20,
        10,
        max(1, (1 - conscientiousness) * 10),
    ])[0]

    return {
        "primary_communication_channel": primary_channel,
        "communication_style": comm_style,
        "email_response_time": email_resp,
        "uses_emojis_frequently": random.random() < (0.3 + extraversion * 0.4),
        "video_call_comfort": random.choices(["Very comfortable", "Comfortable", "Neutral", "Uncomfortable", "Avoids"], weights=[20, 30, 25, 15, 10])[0],
        "avg_daily_messages_sent": random.choices([5, 20, 50, 100, 200, 500], weights=[5, 20, 30, 25, 15, 5])[0],
        "ghosting_tendency": random.random() < (personality["impulsiveness"] * 0.2 + (1 - agreeableness) * 0.1),
    }


# ── TRAVEL ─────────────────────────────────────────────────────────────────────

TRAVEL_STYLES = ["Budget backpacker", "Luxury traveler", "Business traveler", "Family traveler", "Solo explorer", "Adventure traveler", "Staycation lover", "Road tripper", "Cruiser"]
TRAVEL_FREQUENCIES = ["Never", "Once a year", "Twice a year", "3–4 times a year", "Monthly", "Weekly (business)"]

def generate_travel(age: int, financial_class: str, personality: dict, relationship: str, children: int) -> dict:
    openness = personality["personality_openness"]
    adventure = personality["adventure_seeking"]
    risk_tol = personality["risk_tolerance"]

    freq_map = {
        "Very Poor": ["Never", "Once a year"],
        "Lower Middle Class": ["Never", "Once a year", "Twice a year"],
        "Middle Class": ["Once a year", "Twice a year", "3–4 times a year"],
        "Upper Middle Class": ["Twice a year", "3–4 times a year", "Monthly"],
        "Upper Class": ["3–4 times a year", "Monthly", "Weekly (business)"],
        "Rich": ["Monthly", "Weekly (business)"],
        "Extremely Rich": ["Monthly", "Weekly (business)"],
        "Generational Wealth": ["Monthly", "Weekly (business)"],
    }
    travel_freq = random.choice(freq_map.get(financial_class, ["Once a year", "Twice a year"]))

    style_weights_map = {
        "Very Poor":           [40, 2, 2, 20, 20, 10, 5, 3, 1],
        "Lower Middle Class":  [30, 3, 5, 20, 15, 10, 10, 5, 2],
        "Middle Class":        [15, 8, 10, 25, 15, 15, 8, 5, 3],
        "Upper Middle Class":  [5, 15, 15, 25, 15, 15, 5, 5, 5],
        "Upper Class":         [1, 30, 20, 15, 10, 15, 2, 4, 5],
        "Rich":                [0, 45, 20, 10, 8, 12, 1, 2, 8],
        "Extremely Rich":      [0, 55, 20, 5, 5, 10, 0, 1, 10],
        "Generational Wealth": [0, 60, 15, 5, 5, 8, 0, 1, 10],
    }
    style_weights = style_weights_map.get(financial_class, [10, 15, 10, 20, 15, 15, 7, 5, 3])
    travel_style = random.choices(TRAVEL_STYLES, weights=style_weights)[0]

    if children > 0: travel_style = random.choices(["Family traveler", travel_style], weights=[60, 40])[0]

    destinations_visited = random.choices([1, 3, 5, 10, 20, 30, 50], weights=[
        30 if financial_class == "Very Poor" else 5,
        20, 20, 15, 10, 5, 2
    ])[0]

    return {
        "travel_frequency": travel_freq,
        "travel_style": travel_style,
        "countries_visited": destinations_visited,
        "has_passport": random.random() < {
            "Very Poor": 0.2, "Lower Middle Class": 0.4, "Middle Class": 0.65,
            "Upper Middle Class": 0.85, "Upper Class": 0.95,
            "Rich": 0.99, "Extremely Rich": 0.99, "Generational Wealth": 0.99
        }.get(financial_class, 0.5),
        "prefers_domestic_vs_international": random.choices(["Domestic", "International", "Both"], weights=[30, 30, 40])[0],
        "books_via_app": random.random() < 0.6,
        "average_trip_length_days": random.choices([2, 5, 7, 14, 21, 30], weights=[20, 25, 25, 15, 10, 5])[0],
        "solo_travel_comfortable": random.random() < (adventure * 0.6 + openness * 0.3),
    }


# ── FOOD & DINING ─────────────────────────────────────────────────────────────

CUISINE_TYPES = ["Italian", "Chinese", "Indian", "Mexican", "Japanese", "American", "Thai", "Mediterranean", "French", "Middle Eastern", "Korean", "Ethiopian", "Local / Street food"]
DINING_TYPES = ["Home cook mostly", "Dines out frequently", "Food delivery heavy user", "Meal prep", "Fast food lover", "Fine dining", "Mixed"]

def generate_food(financial_class: str, age: int, personality: dict, diet_type: str) -> dict:
    impulsiveness = personality["impulsiveness"]
    openness = personality["personality_openness"]

    dining_style_map = {
        "Very Poor":           ["Home cook mostly", "Fast food lover"],
        "Lower Middle Class":  ["Home cook mostly", "Fast food lover", "Food delivery heavy user"],
        "Middle Class":        ["Dines out frequently", "Home cook mostly", "Food delivery heavy user", "Meal prep"],
        "Upper Middle Class":  ["Dines out frequently", "Food delivery heavy user", "Meal prep", "Fine dining"],
        "Upper Class":         ["Fine dining", "Dines out frequently", "Food delivery heavy user"],
        "Rich":                ["Fine dining", "Dines out frequently"],
        "Extremely Rich":      ["Fine dining", "Dines out frequently"],
        "Generational Wealth": ["Fine dining", "Dines out frequently"],
    }
    dining_style = random.choice(dining_style_map.get(financial_class, ["Mixed"]))

    fav_cuisines = random.sample(CUISINE_TYPES, k=random.randint(1, 4))
    food_delivery_per_week = random.choices([0, 1, 2, 3, 5, 7], weights=[15, 20, 25, 20, 12, 8])[0]

    monthly_food_spend = {
        "Very Poor": (30, 100), "Lower Middle Class": (80, 250),
        "Middle Class": (200, 500), "Upper Middle Class": (400, 1000),
        "Upper Class": (800, 3000), "Rich": (2000, 10000),
        "Extremely Rich": (5000, 50000), "Generational Wealth": (5000, 100000),
    }.get(financial_class, (100, 400))
    food_spend = round(random.uniform(*monthly_food_spend), 2)

    return {
        "dining_style": dining_style,
        "favorite_cuisines": "; ".join(fav_cuisines),
        "food_delivery_per_week": food_delivery_per_week,
        "monthly_food_spend_usd": food_spend,
        "cooks_at_home": random.choices(["Rarely", "Sometimes", "Often", "Always"], weights=[10, 30, 35, 25])[0],
        "tries_new_foods": random.random() < (openness * 0.7),
        "food_allergies": random.choices(["None", "Gluten", "Lactose", "Nuts", "Shellfish", "Multiple"], weights=[65, 8, 10, 8, 5, 4])[0],
        "food_app_used": random.choice(["Uber Eats", "DoorDash", "Swiggy", "Zomato", "Deliveroo", "None"]),
        "coffee_drinker": random.choices(["Yes", "No", "Occasionally"], weights=[55, 20, 25])[0],
        "alcohol_with_food": random.choices(["Yes", "No", "Occasionally"], weights=[30, 45, 25])[0],
    }


# ── WORK & PRODUCTIVITY ────────────────────────────────────────────────────────

PRODUCTIVITY_TOOLS = ["Notion", "Trello", "Asana", "Jira", "Google Workspace", "Microsoft Office", "Slack", "Zoom", "Obsidian", "Todoist", "None"]
WORK_STYLES = ["Deep focus (long blocks)", "Pomodoro / Short sprints", "Reactive (inbox-driven)", "Collaborative", "Structured schedule", "Ad-hoc / Flexible"]

def generate_work_productivity(age: int, personality: dict, employment: dict) -> dict:
    conscientiousness = personality["personality_conscientiousness"]
    ambition = personality["ambition_score"]
    tech_savviness = personality["tech_savviness"]

    weekly_hours = {
        "Employed full-time": random.gauss(42, 7),
        "Employed part-time": random.gauss(22, 5),
        "Self-employed": random.gauss(50, 12),
        "Freelancer": random.gauss(35, 10),
        "Gig worker": random.gauss(30, 10),
        "Student": random.gauss(20, 8),
        "Retired": 0,
        "Homemaker": random.gauss(40, 8),
        "Unemployed": 0,
        "On leave": 0,
    }.get(employment["employment_status"], random.gauss(40, 8))
    weekly_hours = round(max(0, weekly_hours), 1)

    work_style = random.choices(WORK_STYLES, weights=[
        conscientiousness * 20,
        conscientiousness * 15,
        (1 - conscientiousness) * 15,
        personality["personality_extraversion"] * 20,
        conscientiousness * 15,
        (1 - conscientiousness) * 15,
    ])[0]

    tools_used = random.sample(PRODUCTIVITY_TOOLS, k=random.randint(1, 4)) if tech_savviness > 0.3 else ["None"]

    return {
        "weekly_work_hours": weekly_hours,
        "work_style": work_style,
        "productivity_tools_used": "; ".join(tools_used),
        "has_clear_career_goals": random.random() < (ambition * 0.7 + conscientiousness * 0.2),
        "plans_career_change": random.random() < 0.2,
        "workplace_stress_score": round(min(10, max(1, random.gauss(5, 2))), 1),
        "managerial_role": random.random() < (0.1 + ambition * 0.2 + (0.15 if age > 35 else 0)),
        "avg_commute_minutes": random.choices([0, 10, 20, 30, 45, 60, 90], weights=[15, 10, 20, 25, 15, 10, 5])[0],
        "takes_vacation_days_used": random.randint(0, 25),
        "number_of_jobs_held": max(0, int(random.gauss(
            (employment["years_of_experience"] / 3) + 1, 1
        ))),
        "freelance_clients_monthly": random.randint(1, 15) if employment["employment_status"] == "Freelancer" else 0,
    }


# ── EDUCATION DETAILS ──────────────────────────────────────────────────────────

def generate_education_details(age: int, education: str, personality: dict) -> dict:
    openness = personality["personality_openness"]
    conscientiousness = personality["personality_conscientiousness"]

    # Specific school type
    school_type = random.choice(["Public", "Private", "Home school", "Religious", "International"])
    gpa_range = random.choice(["< 2.0", "2.0–2.5", "2.5–3.0", "3.0–3.5", "3.5–4.0"])

    # Number of certifications / courses
    if education in ["Bachelor's degree", "Master's degree", "PhD / Doctorate", "Professional degree (MD, JD, MBA)"]:
        certifications = random.choices([0, 1, 2, 3, 5, 8], weights=[20, 25, 20, 15, 10, 5])[0]
    else:
        certifications = random.choices([0, 1, 2, 3], weights=[50, 25, 15, 10])[0]

    online_courses = random.choices([0, 1, 2, 5, 10, 20], weights=[20, 20, 20, 20, 13, 7])[0]
    highest_degree = education
    study_field = random.choice([
        "Computer Science", "Business / Management", "Engineering", "Medicine / Healthcare",
        "Law", "Social Sciences", "Arts & Humanities", "Education", "Natural Sciences",
        "Mathematics", "Architecture", "Finance / Economics", "Marketing", "Psychology",
        "No formal field", "Vocational / Trade"
    ])
    learning_style = random.choices(
        ["Visual", "Auditory", "Reading/Writing", "Kinesthetic"],
        weights=[openness * 25, 25, conscientiousness * 25, 25]
    )[0]

    return {
        "education_level": highest_degree,
        "study_field": study_field,
        "school_type": school_type,
        "gpa_range": gpa_range,
        "professional_certifications": certifications,
        "online_courses_completed": online_courses,
        "learning_style": learning_style,
        "enjoys_learning_new_skills": random.random() < (openness * 0.8),
        "has_studied_abroad": random.random() < 0.15,
        "speaks_multiple_languages": random.choices(["Yes", "No"], weights=[35, 65])[0],
        "attends_workshops_seminars": random.random() < (openness * 0.3 + conscientiousness * 0.2),
    }