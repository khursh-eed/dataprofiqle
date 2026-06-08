"""
WARDROBE & FASHION — DEEP DOMAIN
Clothing spend, style preference, brand loyalty, shoe collection,
grooming habits, cosmetics, fragrance, accessories, watch ownership.
"""
import random

FASHION_STYLES = ["Streetwear","Smart casual","Business formal","Athleisure","Bohemian",
                  "Minimalist","Vintage/Thrift","Haute couture","Preppy","Gothic/Alt",
                  "Cottagecore","Y2K revival","No particular style"]

CLOTHING_BRANDS_BY_CLASS = {
    "Very Poor":           ["Primark","H&M basics","Local market","Second-hand"],
    "Lower Middle Class":  ["H&M","Zara","Uniqlo","F21","Target"],
    "Middle Class":        ["Zara","Mango","Tommy Hilfiger","Calvin Klein","Levis"],
    "Upper Middle Class":  ["Ralph Lauren","Hugo Boss","Michael Kors","Coach","Ted Baker"],
    "Upper Class":         ["Gucci","Prada","Louis Vuitton","Burberry","Versace"],
    "Rich":                ["Hermès","Chanel","Dior","Balenciaga","Saint Laurent"],
    "Extremely Rich":      ["Hermès","Chanel","Bespoke tailoring","Couture only"],
    "Generational Wealth": ["Bespoke Savile Row","Couture only","Family heirlooms"],
}

SHOE_BRANDS = {
    "Very Poor":          ["Local brand","Bata","Faux Nike"],
    "Lower Middle Class": ["Nike","Adidas","Puma","Skechers","Reebok"],
    "Middle Class":       ["Nike","Adidas","New Balance","Vans","Converse","Asics"],
    "Upper Middle Class": ["Nike Air Max","Jordan","Timberland","Dr Martens","Clarks"],
    "Upper Class":        ["Common Projects","Golden Goose","Louboutin","Gucci sneakers"],
    "Rich":               ["Louboutin","Manolo Blahnik","Bottega Veneta","Custom"],
    "Extremely Rich":     ["Bespoke cobbler","Berluti","John Lobb","Multiple luxury"],
    "Generational Wealth":["Bespoke only","Antique collection","Multiple luxury"],
}

WATCH_BRANDS = {
    "Very Poor":           ["No watch","Casio"],
    "Lower Middle Class":  ["Casio","Timex","Fossil"],
    "Middle Class":        ["Fossil","Seiko","Michael Kors","Smartwatch (Fitbit/Garmin)"],
    "Upper Middle Class":  ["Apple Watch","TAG Heuer","Hamilton","Tissot"],
    "Upper Class":         ["Rolex","Omega","IWC","Breitling"],
    "Rich":                ["Patek Philippe","Audemars Piguet","Richard Mille","Rolex"],
    "Extremely Rich":      ["Patek Philippe","Richard Mille","Hublot Big Bang","Multiple"],
    "Generational Wealth": ["Patek Philippe","Vintage Rolex collection","Richard Mille"],
}

GROOMING_FREQ = ["Daily elaborate routine","Daily basics only","Every few days","Weekly","Rarely"]
HAIRCUT_FREQ  = ["Weekly","Every 2 weeks","Monthly","Every 2–3 months","Rarely / DIY"]

def generate_wardrobe(financial_class: str, age: int, gender: str, personality: dict) -> dict:
    openness = personality["personality_openness"]
    conscientiousness = personality["personality_conscientiousness"]
    extraversion = personality["personality_extraversion"]
    social_influence = personality["social_influence_score"]

    style = random.choices(
        FASHION_STYLES,
        weights=[12,18,10,12,6,8,8,2,5,3,3,3,10]
    )[0]
    if age > 55:
        style = random.choices(["Smart casual","Business formal","No particular style"],
                                weights=[45,30,25])[0]

    # Spend
    monthly_clothing_spend_map = {
        "Very Poor":(5,30),"Lower Middle Class":(20,80),"Middle Class":(50,200),
        "Upper Middle Class":(150,600),"Upper Class":(500,2000),"Rich":(1500,8000),
        "Extremely Rich":(5000,30000),"Generational Wealth":(10000,100000),
    }
    cl, ch = monthly_clothing_spend_map.get(financial_class,(50,200))
    monthly_clothing = round(random.uniform(cl, ch), 2)

    fav_brand = random.choice(CLOTHING_BRANDS_BY_CLASS.get(financial_class,["Zara"]))
    buys_luxury = financial_class in ["Upper Class","Rich","Extremely Rich","Generational Wealth"]
    buys_secondhand = random.random() < (0.3 - ({"Rich":0.25,"Extremely Rich":0.28,"Generational Wealth":0.29}.get(financial_class,0)))

    # Shoes
    shoe_brand = random.choice(SHOE_BRANDS.get(financial_class,["Nike"]))
    num_shoes = random.choices([1,2,3,5,8,12,20,30],
                                weights=[5,10,20,25,20,12,5,3])[0]
    shoe_monthly_spend = round(monthly_clothing * 0.25, 2)

    # Watch
    has_watch = random.random() < (0.5 + (0.3 if financial_class not in ["Very Poor","Lower Middle Class"] else 0))
    watch_brand = random.choice(WATCH_BRANDS.get(financial_class,["Casio"])) if has_watch else "None"
    watch_value = {
        "Very Poor":0,"Lower Middle Class":random.randint(20,150),
        "Middle Class":random.randint(100,500),"Upper Middle Class":random.randint(300,2000),
        "Upper Class":random.randint(2000,20000),"Rich":random.randint(15000,100000),
        "Extremely Rich":random.randint(50000,500000),"Generational Wealth":random.randint(100000,2000000),
    }.get(financial_class, 0) if has_watch else 0

    # Jewellery
    jewellery_spend_monthly = round(random.uniform(0,500) *
                                     {"Very Poor":0.1,"Lower Middle Class":0.3,"Middle Class":0.8,
                                      "Upper Middle Class":1.5,"Upper Class":3.0,"Rich":6.0,
                                      "Extremely Rich":15.0,"Generational Wealth":25.0}.get(financial_class,1.0), 2)
    owns_luxury_handbag = (financial_class in ["Upper Class","Rich","Extremely Rich","Generational Wealth"]
                            and gender in ["Female","Transgender Female"]
                            and random.random() < 0.7)

    # Grooming
    grooming_freq = random.choices(GROOMING_FREQ, weights=[15,40,20,15,10])[0]
    haircut_freq  = random.choices(HAIRCUT_FREQ, weights=[8,18,30,28,16])[0]
    haircut_avg_cost = round(random.uniform(5,300) *
                              {"Very Poor":0.3,"Lower Middle Class":0.6,"Middle Class":1.0,
                               "Upper Middle Class":1.8,"Upper Class":3.5,"Rich":6.0,
                               "Extremely Rich":12.0,"Generational Wealth":20.0}.get(financial_class,1.0), 2)

    # Cosmetics (more relevant for female but not exclusive)
    uses_skincare = random.random() < (0.5 + (0.3 if gender in ["Female","Transgender Female"] else 0))
    monthly_skincare_spend = round(random.uniform(10,500) *
                                    {"Very Poor":0.2,"Lower Middle Class":0.5,"Middle Class":1.0,
                                     "Upper Middle Class":1.5,"Upper Class":3.0,"Rich":5.0,
                                     "Extremely Rich":10.0,"Generational Wealth":15.0}.get(financial_class,1.0), 2) if uses_skincare else 0
    uses_makeup = (gender in ["Female","Transgender Female","Non-binary","Genderqueer"] and random.random() < 0.65)
    monthly_makeup_spend = round(random.uniform(10,400), 2) if uses_makeup else 0
    skincare_routine_steps = random.choices([0,2,3,5,7,10,12],
                                             weights=[15,15,25,20,15,7,3])[0] if uses_skincare else 0

    # Fragrance
    has_signature_fragrance = random.random() < (0.4 + extraversion*0.2)
    fragrance_brand_tier = random.choice(["Budget (< $30)","Mid-range ($30–$100)",
                                           "Luxury ($100–$300)","Niche/exclusive ($300+)"]) if has_signature_fragrance else "None"

    # Hair treatment
    hair_treatment = random.choice(["Natural / no treatment","Regular colouring","Highlights",
                                     "Keratin / smoothening","Permed","Extensions","Shaved/bald","Locs/braids"])

    total_monthly_appearance_spend = round(
        monthly_clothing + shoe_monthly_spend + jewellery_spend_monthly +
        monthly_skincare_spend + monthly_makeup_spend + haircut_avg_cost/4, 2
    )

    return {
        "fashion_style": style,
        "monthly_clothing_spend_usd": monthly_clothing,
        "favorite_clothing_brand": fav_brand,
        "buys_luxury_fashion": buys_luxury,
        "buys_secondhand_clothing": buys_secondhand,
        "follows_fashion_trends": random.random() < social_influence * 0.6,
        "wardrobe_size_estimate": random.choices(["Minimal (< 20 items)","Average (20–50)","Large (50–100)","Extensive (100+)"],
                                                  weights=[15,40,30,15])[0],
        "shoe_brand_preference": shoe_brand,
        "number_of_shoe_pairs": num_shoes,
        "monthly_shoe_spend_usd": shoe_monthly_spend,
        "has_watch": has_watch,
        "watch_brand": watch_brand,
        "watch_estimated_value_usd": watch_value,
        "monthly_jewellery_spend_usd": jewellery_spend_monthly,
        "owns_luxury_handbag": owns_luxury_handbag,
        "grooming_frequency": grooming_freq,
        "haircut_frequency": haircut_freq,
        "avg_haircut_cost_usd": haircut_avg_cost,
        "hair_treatment_type": hair_treatment,
        "uses_skincare_routine": uses_skincare,
        "skincare_routine_steps": skincare_routine_steps,
        "monthly_skincare_spend_usd": monthly_skincare_spend,
        "uses_makeup": uses_makeup,
        "monthly_makeup_spend_usd": monthly_makeup_spend,
        "has_signature_fragrance": has_signature_fragrance,
        "fragrance_brand_tier": fragrance_brand_tier,
        "total_monthly_appearance_spend_usd": total_monthly_appearance_spend,
        "dresses_to_impress": random.choices(["Always","Usually","Sometimes","Rarely","Never"],
                                              weights=[15,25,30,20,10])[0],
        "clothes_shopping_trigger": random.choice(["Seasonal sales","Emotional mood","Special event",
                                                     "Wardrobe gap","Impulse","Social media inspiration"]),
    }