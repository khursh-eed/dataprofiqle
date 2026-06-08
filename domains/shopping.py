"""
SHOPPING & PAYMENTS DOMAIN
Correlated with: financial_class, impulsiveness, age, gender, personality
"""

import random

PAYMENT_METHODS = ["Credit card", "Debit card", "Cash", "UPI / Mobile pay", "Buy Now Pay Later", "Crypto", "PayPal", "Bank transfer"]
SHOPPING_CHANNELS = ["Online only", "In-store only", "Mixed", "Mostly online", "Mostly in-store"]
BRAND_PREFERENCES = ["Luxury brands", "Mid-range brands", "Budget / Value brands", "Local brands", "No preference", "Sustainable brands"]
PRODUCT_CATEGORIES = ["Electronics", "Fashion", "Groceries", "Beauty & Personal care", "Home & Kitchen", "Books", "Sports", "Travel", "Gaming", "Toys / Kids", "Automotive", "Jewelry", "Furniture"]

def generate_shopping(financial_class: str, age: int, gender: str,
                      personality: dict, children: int) -> dict:
    impulsiveness = personality["impulsiveness"]
    conscientiousness = personality["personality_conscientiousness"]
    openness = personality["personality_openness"]
    tech_savviness = personality["tech_savviness"]
    social_influence = personality["social_influence_score"]

    # Monthly shopping spend (USD)
    spend_ranges = {
        "Very Poor":           (10, 80),
        "Lower Middle Class":  (50, 250),
        "Middle Class":        (150, 600),
        "Upper Middle Class":  (400, 1500),
        "Upper Class":         (1000, 5000),
        "Rich":                (3000, 20000),
        "Extremely Rich":      (10000, 100000),
        "Generational Wealth": (20000, 500000),
    }
    sl, sh = spend_ranges.get(financial_class, (100, 500))
    monthly_shopping_spend = round(random.uniform(sl, sh) * (1 + impulsiveness * 0.5), 2)

    # Impulse buy frequency
    impulse_freq = random.choices(
        ["Never", "Rarely", "Occasionally", "Frequently", "Very Frequently"],
        weights=[
            max(1, (1 - impulsiveness) * 40),
            max(1, (1 - impulsiveness) * 30),
            20,
            max(1, impulsiveness * 30),
            max(1, impulsiveness * 20),
        ]
    )[0]

    # Discount sensitivity: inverse of class richness, boosted by conscientiousness
    discount_sensitivity = random.choices(
        ["Always hunts deals", "Usually looks for deals", "Sometimes", "Rarely", "Never bothers"],
        weights=[
            max(1, (1 - ({"Very Poor": 0, "Lower Middle Class": 0.1, "Middle Class": 0.3, "Upper Middle Class": 0.5,
                          "Upper Class": 0.7, "Rich": 0.8, "Extremely Rich": 0.9, "Generational Wealth": 0.95}.get(financial_class, 0.3))) * 40),
            25, 20, 10, 5
        ]
    )[0]

    # Brand preference
    brand_map = {
        "Very Poor":           ["Budget / Value brands", "Local brands"],
        "Lower Middle Class":  ["Budget / Value brands", "Mid-range brands", "Local brands"],
        "Middle Class":        ["Mid-range brands", "Budget / Value brands", "Local brands"],
        "Upper Middle Class":  ["Mid-range brands", "Luxury brands", "Sustainable brands"],
        "Upper Class":         ["Luxury brands", "Mid-range brands", "Sustainable brands"],
        "Rich":                ["Luxury brands", "Sustainable brands"],
        "Extremely Rich":      ["Luxury brands"],
        "Generational Wealth": ["Luxury brands", "Sustainable brands"],
    }
    brand_pref = random.choice(brand_map.get(financial_class, ["Mid-range brands"]))

    # Online vs in-store based on age and tech savviness
    if age < 35 and tech_savviness > 0.6:
        channel = random.choices(SHOPPING_CHANNELS, weights=[35, 5, 20, 30, 10])[0]
    elif age > 55:
        channel = random.choices(SHOPPING_CHANNELS, weights=[10, 35, 25, 10, 20])[0]
    else:
        channel = random.choices(SHOPPING_CHANNELS, weights=[20, 20, 30, 20, 10])[0]

    # Payment method
    if tech_savviness > 0.7:
        payment = random.choices(PAYMENT_METHODS, weights=[25, 20, 5, 25, 10, 8, 5, 2])[0]
    elif age > 55:
        payment = random.choices(PAYMENT_METHODS, weights=[15, 25, 35, 5, 2, 1, 10, 7])[0]
    else:
        payment = random.choices(PAYMENT_METHODS, weights=[25, 30, 15, 15, 7, 2, 5, 1])[0]

    # Top product categories
    gender_boost = {}
    if gender in ["Female", "Transgender Female"]:
        gender_boost = {"Fashion": 1.5, "Beauty & Personal care": 1.8, "Home & Kitchen": 1.3, "Jewelry": 1.4}
    elif gender in ["Male", "Transgender Male"]:
        gender_boost = {"Electronics": 1.5, "Gaming": 1.4, "Automotive": 1.3, "Sports": 1.3}

    n_cats = random.randint(2, 5)
    if children > 0:
        cat_pool = PRODUCT_CATEGORIES + ["Toys / Kids", "Groceries", "Home & Kitchen"]
    else:
        cat_pool = PRODUCT_CATEGORIES
    fav_categories = random.sample(cat_pool, min(n_cats, len(cat_pool)))

    # Social influence on purchases
    influenced_by_social = random.random() < social_influence * 0.7
    social_channel = random.choice(["Instagram", "TikTok", "YouTube", "Pinterest", "Facebook", "Word of mouth", "None"]) if influenced_by_social else "None"

    # Subscription boxes
    has_subscription = random.random() < (0.15 + tech_savviness * 0.2 + openness * 0.1)
    subscription_types = random.sample(
        ["Netflix", "Spotify", "Amazon Prime", "Meal kits", "Fashion box", "Gym", "Beauty box", "Gaming subscription", "Cloud storage"],
        k=random.randint(1, 4)
    ) if has_subscription else []

    # Returns behavior
    returns_freq = random.choices(
        ["Never", "Rarely", "Sometimes", "Often", "Frequently"],
        weights=[15, 35, 30, 15, 5]
    )[0]

    return {
        "monthly_shopping_spend_usd": monthly_shopping_spend,
        "impulse_buy_frequency": impulse_freq,
        "discount_sensitivity": discount_sensitivity,
        "preferred_brand_tier": brand_pref,
        "shopping_channel": channel,
        "preferred_payment_method": payment,
        "favorite_product_categories": "; ".join(fav_categories),
        "influenced_by_social_media": influenced_by_social,
        "social_shopping_channel": social_channel,
        "has_active_subscriptions": has_subscription,
        "subscription_services": "; ".join(subscription_types) if subscription_types else "None",
        "product_return_frequency": returns_freq,
        "uses_loyalty_programs": random.choices(["Yes", "No"], weights=[45, 55])[0],
        "shops_sustainably": random.random() < (openness * 0.3 + conscientiousness * 0.2),
        "average_basket_size_items": random.randint(1, 15),
        "preferred_shopping_day": random.choice(["Weekday", "Weekend", "No preference"]),
        "uses_comparison_sites": random.choices(["Yes", "No", "Sometimes"], weights=[40, 30, 30])[0],
        "buys_secondhand": random.random() < (0.1 + (1 - {"Very Poor": 0.0, "Lower Middle Class": 0.1, "Middle Class": 0.3,
                                                           "Upper Middle Class": 0.5, "Upper Class": 0.7, "Rich": 0.85,
                                                           "Extremely Rich": 0.9, "Generational Wealth": 0.9}.get(financial_class, 0.3)) * 0.3),
    }