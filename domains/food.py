"""
FOOD & DINING — DEEP DOMAIN
Extends base food module with granular meal timing, restaurant preferences,
food delivery habits, cooking skill level, kitchen appliance usage, calorie
awareness, ethnic food preferences, food photography behaviour.
"""
import random

RESTAURANT_TYPES = ["Fast food","Casual dining","Fine dining","Street food","Buffet",
                     "Food truck","Café/Bistro","Izakaya/Tapas","Cloud kitchen delivery only"]
FOOD_DELIVERY_APPS = ["Uber Eats","DoorDash","Swiggy","Zomato","Deliveroo",
                       "Grab Food","FoodPanda","Just Eat","Talabat"]
COOKING_SKILL = ["Cannot cook (relies on others)","Basic (eggs, pasta, toast)",
                  "Intermediate (can follow recipes)","Advanced (improvises dishes)",
                  "Expert / Professional level"]
MEAL_KIT_SERVICES = ["HelloFresh","Blue Apron","Green Chef","EveryPlate","Sunbasket",
                      "Factor","None"]
KITCHEN_TOOLS_USED = ["Instant Pot / Pressure cooker","Air fryer","Stand mixer","Cast iron pan",
                       "Wok","Sous vide","Juicer","Blender","Food processor",
                       "BBQ / Grill","Bread maker","Pasta machine"]
FOOD_PHOTOGRAPHY = ["Never","Rarely (special occasions)","Sometimes","Always before eating"]
SNACK_TYPES = ["Chips/crisps","Chocolate","Fruit","Nuts","Yoghurt","Cookies","Ice cream",
               "Protein bars","No snacking habit"]

def generate_food_deep(financial_class: str, age: int, personality: dict,
                        diet_type: str, gender: str, children: int) -> dict:
    openness = personality["personality_openness"]
    conscientiousness = personality["personality_conscientiousness"]
    impulsiveness = personality["impulsiveness"]
    extraversion = personality["personality_extraversion"]
    social_influence = personality["social_influence_score"]

    # ── Cooking ─────────────────────────────────────────────────────────────
    cooking_skill = random.choices(
        COOKING_SKILL,
        weights=[
            max(1,(1-conscientiousness)*15),
            25,
            30,
            max(1,conscientiousness*20 + openness*10),
            max(1,openness*5)
        ]
    )[0]
    cooks_from_scratch_pct = round(random.gauss(
        {"Cannot cook (relies on others)":5,
         "Basic (eggs, pasta, toast)":25,
         "Intermediate (can follow recipes)":50,
         "Advanced (improvises dishes)":70,
         "Expert / Professional level":85}.get(cooking_skill, 40), 10
    ), 1)
    cooks_from_scratch_pct = round(max(0, min(100, cooks_from_scratch_pct)), 1)

    favourite_cuisine_to_cook = random.choice(["Italian","Indian","Chinese","Mexican",
                                                "American BBQ","Mediterranean","Japanese",
                                                "Thai","French","Middle Eastern","Whatever's quick"])
    uses_recipe_app = random.random() < (conscientiousness*0.4 + openness*0.2)
    recipe_app = random.choice(["Yummly","Tasty","AllRecipes","YouTube","TikTok recipes","None"]) if uses_recipe_app else "None"

    kitchen_tools = random.sample(KITCHEN_TOOLS_USED, k=random.randint(0,5))

    # ── Meals per day ────────────────────────────────────────────────────────
    meals_per_day = random.choices([1,2,3,4,5,6],
                                    weights=[8,15,40,20,10,7])[0]
    skips_meals = random.random() < (impulsiveness*0.3 + (0.2 if diet_type == "Intermittent fasting" else 0))
    meal_skipped_most = random.choice(["Breakfast","Lunch","Dinner","None"]) if skips_meals else "None"
    eats_after_10pm = random.random() < (impulsiveness*0.35 + (0.2 if age < 30 else 0))

    # ── Dining out ───────────────────────────────────────────────────────────
    dine_out_times_week = random.choices([0,1,2,3,4,5,7,14],
                                          weights=[10,15,20,20,15,10,7,3])[0]
    fav_restaurant_type = random.choices(
        RESTAURANT_TYPES,
        weights=[
            max(1,(1-{"Very Poor":0,"Lower Middle Class":0.1,"Middle Class":0.3,
                       "Upper Middle Class":0.5,"Upper Class":0.7,"Rich":0.85,
                       "Extremely Rich":0.9,"Generational Wealth":0.9}.get(financial_class,0.3))*25),
            20,
            max(1,{"Upper Class":15,"Rich":25,"Extremely Rich":35,"Generational Wealth":35}.get(financial_class,5)),
            15,5,8,12,5,5
        ]
    )[0]
    avg_restaurant_bill_usd = round(random.uniform(5, 500) *
                                     {"Very Poor":0.2,"Lower Middle Class":0.5,"Middle Class":1.0,
                                      "Upper Middle Class":2.0,"Upper Class":5.0,"Rich":12.0,
                                      "Extremely Rich":30.0,"Generational Wealth":50.0}.get(financial_class,1.0), 2)
    tips_generously = random.choices(["Never","10% or less","Standard (15–18%)","20%","25%+"],
                                      weights=[10,15,35,25,15])[0]

    # ── Food delivery ─────────────────────────────────────────────────────────
    uses_delivery = random.random() < 0.70
    delivery_times_week = random.choices([0,1,2,3,5,7],
                                          weights=[20,20,22,18,12,8])[0] if uses_delivery else 0
    fav_delivery_app = random.choice(FOOD_DELIVERY_APPS) if uses_delivery else "None"
    avg_delivery_order_usd = round(random.uniform(8,100), 2) if uses_delivery else 0
    monthly_delivery_spend = round(delivery_times_week * 4.3 * avg_delivery_order_usd, 2)

    # ── Meal kits ─────────────────────────────────────────────────────────────
    uses_meal_kit = random.random() < 0.12
    meal_kit_service = random.choice(MEAL_KIT_SERVICES[:-1]) if uses_meal_kit else "None"
    meal_kit_monthly = round(random.uniform(40,200), 2) if uses_meal_kit else 0

    # ── Snacking ─────────────────────────────────────────────────────────────
    snacks_per_day = random.choices([0,1,2,3,4,5], weights=[10,20,30,22,12,6])[0]
    fav_snack = random.choice(SNACK_TYPES)
    late_night_snacking = random.random() < (impulsiveness*0.4 + (0.2 if age < 30 else 0))

    # ── Grocery shopping ─────────────────────────────────────────────────────
    grocery_trips_per_week = random.choices([0.5,1,2,3,4,7],
                                             weights=[10,30,30,18,8,4])[0]
    monthly_grocery_spend = round(random.uniform(50,1000) *
                                   {"Very Poor":0.4,"Lower Middle Class":0.7,"Middle Class":1.0,
                                    "Upper Middle Class":1.5,"Upper Class":2.5,"Rich":4.0,
                                    "Extremely Rich":8.0,"Generational Wealth":10.0}.get(financial_class,1.0), 2)
    shops_at_organic_store = random.random() < (openness*0.3 + conscientiousness*0.2 +
                                                  (0.3 if financial_class not in ["Very Poor","Lower Middle Class"] else 0))
    uses_grocery_delivery = random.random() < 0.35

    # ── Food photography & culture ─────────────────────────────────────────────
    food_photography_habit = random.choices(
        FOOD_PHOTOGRAPHY,
        weights=[30, 25, 30, 15]
    )[0]
    posts_food_on_social = random.random() < (social_influence*0.5 + (0.15 if age < 35 else 0))
    follows_food_influencers = random.random() < (social_influence*0.4)
    has_food_intolerance = random.random() < 0.18

    total_monthly_food_spend = round(
        monthly_grocery_spend + monthly_delivery_spend + meal_kit_monthly +
        dine_out_times_week * 4.3 * avg_restaurant_bill_usd, 2
    )

    return {
        # Cooking
        "cooking_skill_level": cooking_skill,
        "cooks_from_scratch_pct": cooks_from_scratch_pct,
        "favourite_cuisine_to_cook": favourite_cuisine_to_cook,
        "uses_recipe_app": uses_recipe_app,
        "recipe_app_used": recipe_app,
        "kitchen_tools_owned": "; ".join(kitchen_tools) if kitchen_tools else "None",

        # Meals
        "meals_per_day": meals_per_day,
        "skips_meals": skips_meals,
        "meal_skipped_most": meal_skipped_most,
        "eats_after_10pm": eats_after_10pm,

        # Dining out
        "dine_out_times_per_week": dine_out_times_week,
        "favourite_restaurant_type": fav_restaurant_type,
        "avg_restaurant_bill_usd": avg_restaurant_bill_usd,
        "tipping_habit": tips_generously,

        # Food delivery
        "uses_food_delivery_apps": uses_delivery,
        "food_delivery_times_per_week": delivery_times_week,
        "favourite_delivery_app": fav_delivery_app,
        "avg_delivery_order_usd": avg_delivery_order_usd,
        "monthly_food_delivery_spend_usd": monthly_delivery_spend,

        # Meal kits & grocery
        "uses_meal_kit_service": uses_meal_kit,
        "meal_kit_service": meal_kit_service,
        "meal_kit_monthly_spend_usd": meal_kit_monthly,
        "grocery_trips_per_week": grocery_trips_per_week,
        "monthly_grocery_spend_usd": monthly_grocery_spend,
        "shops_at_organic_store": shops_at_organic_store,
        "uses_grocery_delivery": uses_grocery_delivery,

        # Snacking
        "snacks_per_day": snacks_per_day,
        "favourite_snack_type": fav_snack,
        "late_night_snacking": late_night_snacking,

        # Food culture
        "food_photography_habit": food_photography_habit,
        "posts_food_on_social_media": posts_food_on_social,
        "follows_food_influencers": follows_food_influencers,
        "has_food_intolerance": has_food_intolerance,
        "calorie_aware": random.choices(["Tracks calories","Roughly aware","Not aware"],
                                         weights=[20,45,35])[0],
        "total_monthly_food_spend_usd": total_monthly_food_spend,
    }