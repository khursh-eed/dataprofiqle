# """
# MASTER PROFILE BUILDER
# Combines all domain generators into a single ~1000-column flat record.
# Orchestrates: Identity → Personality → Financial → All Domains
# in the correct dependency order.
# """

# import random
# from core.identity import (
#     GENDER_OPTIONS, ETHNICITY_GROUPS,
#     generate_identity
# )
# from core.personality import generate_personality
# from core.financial import (
#     FINANCIAL_CLASSES, FINANCIAL_CLASS_WEIGHTS,
#     generate_employment, generate_financials,
#     CLASS_EDUCATION_MAP
# )
# from domains.health import generate_health
# from domains.shopping import generate_shopping
# from domains.media import generate_content
# from domains.social_comm_travel_food import (
#     generate_social, generate_communication,
#     generate_travel, generate_food,
#     generate_work_productivity, generate_education_details
# )
# from domains.digital_misc import (
#     generate_digital, generate_mobility,
#     generate_environment, generate_family_parenting,
#     generate_hobbies
# )
# from domains.extra.spirituality import generate_spirituality_deep
# from domains.extra.home import generate_home_deep
# from domains.extra.pets import generate_pets_deep

# from domains.travel import generate_travel_deep
# from domains.vehicle import generate_vehicle
# from domains.fashion import generate_wardrobe
# from domains.relationship import generate_relationships_deep
# from domains.career import generate_career_deep
# from domains.finance import generate_finance_deep
# from domains.food import generate_food_deep



# def pick_age() -> int:
#     """
#     Realistic age distribution:
#     - 5% under 18
#     - 20% 18–25 (young adults)
#     - 30% 26–40
#     - 25% 41–60
#     - 15% 61–80
#     - 5% 80+
#     """
#     bracket = random.choices(
#         [(0, 17), (18, 25), (26, 40), (41, 60), (61, 80), (81, 99)],
#         weights=[5, 20, 30, 25, 15, 5]
#     )[0]
#     return random.randint(*bracket)


# def pick_gender() -> str:
#     return random.choices(
#         GENDER_OPTIONS,
#         weights=[48, 48, 1.5, 0.5, 0.5, 0.5, 1.0]
#     )[0]


# def pick_ethnicity() -> str:
#     return random.choices(
#         ETHNICITY_GROUPS,
#         weights=[
#             22,  # White / Caucasian
#             8,   # Black / African American
#             8,   # Hispanic / Latino
#             10,  # East Asian
#             15,  # South Asian
#             7,   # Southeast Asian
#             6,   # Middle Eastern / North African
#             1,   # Native American
#             1,   # Pacific Islander
#             5,   # Mixed / Multiracial
#             2,   # Central Asian
#             2,   # East African
#             2,   # West African
#             1,   # Southern African
#             2,   # Caribbean
#             1,   # Jewish
#             0.5, # Roma / Romani
#             2,   # Slavic
#             1.5, # Nordic / Scandinavian
#             2,   # Other
#         ]
#     )[0]


# def pick_financial_class() -> str:
#     return random.choices(FINANCIAL_CLASSES, weights=FINANCIAL_CLASS_WEIGHTS)[0]


# def pick_education(financial_class: str, age: int) -> str:
#     pool = CLASS_EDUCATION_MAP.get(financial_class, ["Secondary school / High school diploma"])
#     # Students haven't completed the highest level yet
#     if age < 18:
#         return random.choice(["Some secondary school", "Secondary school / High school diploma"])
#     if age < 22:
#         return random.choice(["Secondary school / High school diploma", "Some college", pool[0]])
#     return random.choice(pool)


# def generate_profile(profile_id: int) -> dict:
#     """Generate one complete synthetic human behavior profile."""

#     # ── Step 1: Core demographics ─────────────────────────────────────────────
#     age = pick_age()
#     gender = pick_gender()
#     ethnicity = pick_ethnicity()
#     financial_class = pick_financial_class()
#     education = pick_education(financial_class, age)

#     # ── Step 2: Identity ───────────────────────────────────────────────────────
#     identity = generate_identity(age, gender, ethnicity, financial_class)
#     relationship = identity["relationship_status"]
#     children = identity["number_of_children"]

#     # ── Step 3: Personality (drives everything downstream) ─────────────────────
#     personality = generate_personality(age, financial_class, education, gender)

#     # ── Step 4: Financial & Employment ─────────────────────────────────────────
#     employment = generate_employment(age, financial_class, education)
#     financials = generate_financials(age, financial_class, education, relationship, children)

#     # ── Step 5: Domain generators ──────────────────────────────────────────────
#     health = generate_health(age, identity["bmi"], financial_class, personality, gender)

#     shopping = generate_shopping(financial_class, age, gender, personality, children)
#     media = generate_content(age, financial_class, personality)
#     social = generate_social(age, personality, relationship)
#     comm = generate_communication(age, personality)
#     travel = generate_travel(age, financial_class, personality, relationship, children)
#     food = generate_food(financial_class, age, personality, health["diet_type"])
#     work_prod = generate_work_productivity(age, personality, employment)
#     edu_detail = generate_education_details(age, education, personality)
#     digital = generate_digital(age, personality, financial_class)
#     mobility = generate_mobility(age, financial_class, personality, identity["country_of_residence"])
#     environment = generate_environment(personality, age, financial_class)
#     family = generate_family_parenting(age, children, personality, relationship)
#     hobbies = generate_hobbies(personality, age, financial_class)
#     spirituality = generate_spirituality_deep(identity["religion"],personality,age)
#     home = generate_home_deep(financial_class,age,identity["living_situation"],children, personality)
#     pets = generate_pets_deep(age,identity["living_situation"],personality,financial_class,relationship,children)
#     # pass
#     travel_deep = generate_travel_deep(age, financial_class, personality, relationship, children, has_passport=True)
#     vehicle = generate_vehicle(financial_class, age, personality, has_car=True)
#     fashion = generate_wardrobe(financial_class, age,gender,personality)
#     relationships = generate_relationships_deep(age, relationship,personality, gender, children)
#     career = generate_career_deep(age, financial_class, education,employment,personality)
#     finance = generate_finance_deep(age,financial_class,personality,annual_income=10)
#     foods = generate_food_deep(financial_class,personality,health["diet_type"],gender,children)

   








#     # ── Step 6: Assemble flat record ───────────────────────────────────────────
#     profile = {
#         "profile_id": profile_id,

#         # Identity
#         **identity,

#         # Education (high-level in identity block)
#         "education_level": education,

#         # Personality
#         **personality,

#         # Employment
#         **employment,

#         # Financials
#         **financials,

#         # Health
#         **health,

#         # Shopping
#         **shopping,

#         # Media / Content
#         **media,

#         # Social
#         **social,

#         # Communication
#         **comm,

#         # Travel
#         **travel,

#         # Food
#         **food,

#         # Work Productivity
#         **work_prod,

#         # Education Details
#         **edu_detail,

#         # Digital / Tech
#         **digital,

#         # Mobility
#         **mobility,

#         # Environment
#         **environment,

#         # Family / Parenting
#         **family,

#         # Hobbies / Leisure
#         **hobbies,

#         # Spirituality / Beliefs
#         **spirituality,

#         # Home Environment
#         **home,

#         # Pets
#         **pets,


#     }

#     return profile


"""
MASTER PROFILE BUILDER — v2
Wires every domain generator into one flat ~500+ column record.
Dependency order: Identity → Personality → Financial → all domains
"""
import random
from core.identity import GENDER_OPTIONS, ETHNICITY_GROUPS, generate_identity
from core.personality import generate_personality
from core.financial import (FINANCIAL_CLASSES, FINANCIAL_CLASS_WEIGHTS,
                              generate_employment, generate_financials, CLASS_EDUCATION_MAP)

# Original domains
from domains.health          import generate_health
from domains.shopping        import generate_shopping
from domains.media           import generate_content
from domains.social_comm_travel_food import (generate_social, generate_communication,
                                              generate_work_productivity, generate_education_details)
from domains.digital_misc    import (generate_digital, generate_environment,
                                      generate_family_parenting, generate_hobbies)

# Deep domains (created in previous step, live in domains/)
from domains.extra.pets  import generate_pets_deep
from domains.extra.home       import generate_home_deep
from domains.extra.spirituality import generate_spirituality_deep
from domains.vehicle     import generate_vehicle
from domains.fashion  import generate_wardrobe
from domains.relationship import generate_relationships_deep
from domains.career      import generate_career_deep
from domains.finance     import generate_finance_deep
from domains.food       import generate_food_deep
from domains.travel      import generate_travel_deep
from domains.music_behavior    import generate_music_behavior
from domains.cognitive_style   import generate_cognitive_style
from domains.childhood         import generate_childhood
from domains.internet_behavior import generate_internet_behavior


def pick_age() -> int:
    bracket = random.choices(
        [(0,17),(18,25),(26,40),(41,60),(61,80),(81,99)],
        weights=[5,20,30,25,15,5]
    )[0]
    return random.randint(*bracket)

def pick_gender() -> str:
    return random.choices(GENDER_OPTIONS, weights=[48,48,1.5,0.5,0.5,0.5,1.0])[0]

def pick_ethnicity() -> str:
    return random.choices(
        ETHNICITY_GROUPS,
        weights=[22,8,8,10,15,7,6,1,1,5,2,2,2,1,2,1,0.5,2,1.5,2]
    )[0]

def pick_financial_class() -> str:
    return random.choices(FINANCIAL_CLASSES, weights=FINANCIAL_CLASS_WEIGHTS)[0]

def pick_education(financial_class: str, age: int) -> str:
    pool = CLASS_EDUCATION_MAP.get(financial_class, ["Secondary school / High school diploma"])
    if age < 18:
        return random.choice(["Some secondary school","Secondary school / High school diploma"])
    if age < 22:
        return random.choice(["Secondary school / High school diploma","Some college",pool[0]])
    return random.choice(pool)


def generate_profile(profile_id: int) -> dict:
    """Generate one complete synthetic human behaviour profile."""

    # ── Step 1: Core demographics ─────────────────────────────────────────────
    age              = pick_age()
    gender           = pick_gender()
    ethnicity        = pick_ethnicity()
    financial_class  = pick_financial_class()
    education        = pick_education(financial_class, age)

    # ── Step 2: Identity ──────────────────────────────────────────────────────
    identity         = generate_identity(age, gender, ethnicity, financial_class)
    relationship     = identity["relationship_status"]
    children         = identity["number_of_children"]
    religion         = identity["religion"]
    bmi              = identity["bmi"]
    living_situation = identity["living_situation"]
    country          = identity["country_of_residence"]

    # ── Step 3: Personality ───────────────────────────────────────────────────
    personality      = generate_personality(age, financial_class, education, gender)

    # ── Step 4: Financial & Employment ───────────────────────────────────────
    employment       = generate_employment(age, financial_class, education)
    financials       = generate_financials(age, financial_class, education, relationship, children)
    annual_income    = financials["annual_income_usd"]
    has_car          = financials["has_car"]
    car_type         = financials.get("car_type","None")

    # ── Step 5: Domain generators  ────────────────────────────────────────────
    health           = generate_health(age, bmi, financial_class, personality, gender)
    diet_type        = health["diet_type"]

    food             = generate_food_deep(financial_class, age, personality, diet_type, gender, children)
    travel           = generate_travel_deep(age, financial_class, personality, relationship,
                                             children, financials.get("has_passport", False) if False else True)
    shopping         = generate_shopping(financial_class, age, gender, personality, children)
    media            = generate_content(age, financial_class, personality)
    social           = generate_social(age, personality, relationship)
    comm             = generate_communication(age, personality)
    work_prod        = generate_work_productivity(age, personality, employment)
    edu_detail       = generate_education_details(age, education, personality)
    digital          = generate_digital(age, personality, financial_class)
    environment      = generate_environment(personality, age, financial_class)
    family           = generate_family_parenting(age, children, personality, relationship)
    hobbies          = generate_hobbies(personality, age, financial_class)

    # Deep domains
    pets             = generate_pets_deep(age, living_situation, personality,
                                           financial_class, relationship, children)
    home             = generate_home_deep(financial_class, age, living_situation,
                                           children, personality)
    spirituality     = generate_spirituality_deep(religion, personality, age)
    vehicle          = generate_vehicle(financial_class, age, personality, has_car)
    wardrobe         = generate_wardrobe(financial_class, age, gender, personality)
    relationships    = generate_relationships_deep(age, relationship, personality, gender, children)
    career           = generate_career_deep(age, financial_class, education, employment, personality)
    finance_deep     = generate_finance_deep(age, financial_class, personality,
                                              annual_income)
    
    music       = generate_music_behavior(age, personality, financial_class)
    cognitive   = generate_cognitive_style(age, education, personality)
    childhood   = generate_childhood(age, financial_class, personality)
    internet    = generate_internet_behavior(age, personality, financial_class)

    # ── Step 6: Assemble flat record ──────────────────────────────────────────
    profile = {
        "profile_id": profile_id,
        **identity,
        "education_level": education,
        **personality,
        **employment,
        **financials,
        **health,
        **food,
        **travel,
        **shopping,
        **media,
        **social,
        **comm,
        **work_prod,
        **edu_detail,
        **digital,
        **environment,
        **family,
        **hobbies,
        **pets,
        **home,
        **spirituality,
        **vehicle,
        **wardrobe,
        **relationships,
        **career,
        **finance_deep,
        **music,
        **cognitive,
        **childhood,
        **internet
    }

    return profile