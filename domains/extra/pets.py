"""
PETS DOMAIN — DEEP VERSION
Every pet attribute: type, breed, cost, food, vet, insurance, behavior,
timeline (age of pet), acquisition story, and relationship quality.
"""

import random

PET_TYPES = ["Dog", "Cat", "Fish", "Bird", "Rabbit", "Hamster", "Guinea pig",
             "Reptile (lizard/snake)", "Turtle", "Horse", "Ferret", "Parrot", "No pet"]

DOG_BREEDS = ["Labrador Retriever", "Golden Retriever", "German Shepherd", "French Bulldog",
               "Bulldog", "Poodle", "Beagle", "Rottweiler", "Dachshund", "Shih Tzu",
               "Siberian Husky", "Doberman", "Great Dane", "Boxer", "Mixed/Rescue"]
CAT_BREEDS  = ["Persian", "Maine Coon", "Siamese", "Ragdoll", "Bengal", "British Shorthair",
                "Sphynx", "Scottish Fold", "Abyssinian", "Mixed/Rescue"]
BIRD_BREEDS = ["Budgerigar", "Cockatiel", "African Grey", "Lovebird", "Canary", "Macaw"]
REPTILE_BREEDS = ["Bearded Dragon", "Ball Python", "Leopard Gecko", "Blue-Tongued Skink", "Red-Eared Slider"]

ACQUISITION_METHODS = ["Rescued from shelter", "Bought from breeder", "Gift from family",
                        "Found as stray", "Inherited", "Bought from pet store",
                        "Adopted from friend", "Online marketplace"]

TRAINING_LEVELS = ["Not trained", "Basic commands only", "Intermediate", "Advanced", "Professionally trained"]
PERSONALITY_TYPES_PET = ["Calm and lazy", "Hyperactive", "Affectionate", "Independent/aloof",
                           "Aggressive", "Playful", "Anxious", "Loyal and protective"]

def _pet_avg_lifespan(pet_type: str) -> tuple:
    """Returns (min_years, max_years) expected lifespan."""
    return {
        "Dog": (10, 15), "Cat": (12, 20), "Fish": (1, 10), "Bird": (5, 15),
        "Rabbit": (8, 12), "Hamster": (2, 3), "Guinea pig": (4, 7),
        "Reptile (lizard/snake)": (10, 30), "Turtle": (20, 80), "Horse": (25, 35),
        "Ferret": (5, 10), "Parrot": (20, 80),
    }.get(pet_type, (5, 15))

def _acquisition_cost(pet_type: str, financial_class: str) -> float:
    base = {
        "Dog": (50, 4000), "Cat": (20, 2000), "Fish": (5, 500),
        "Bird": (20, 3000), "Rabbit": (20, 300), "Hamster": (5, 50),
        "Guinea pig": (20, 100), "Reptile (lizard/snake)": (50, 1000),
        "Turtle": (20, 500), "Horse": (2000, 50000), "Ferret": (100, 500), "Parrot": (300, 5000),
    }.get(pet_type, (50, 500))
    # Richer people buy more expensive breeds
    multiplier = {"Very Poor": 0.3, "Lower Middle Class": 0.5, "Middle Class": 0.8,
                  "Upper Middle Class": 1.2, "Upper Class": 1.8, "Rich": 2.5,
                  "Extremely Rich": 4.0, "Generational Wealth": 5.0}.get(financial_class, 1.0)
    lo, hi = base
    return round(random.uniform(lo, hi) * multiplier, 2)

def _monthly_food_cost(pet_type: str) -> float:
    return {
        "Dog": random.uniform(30, 150), "Cat": random.uniform(20, 80),
        "Fish": random.uniform(5, 30), "Bird": random.uniform(10, 50),
        "Rabbit": random.uniform(15, 50), "Hamster": random.uniform(5, 20),
        "Guinea pig": random.uniform(10, 30), "Reptile (lizard/snake)": random.uniform(20, 80),
        "Turtle": random.uniform(10, 40), "Horse": random.uniform(200, 800),
        "Ferret": random.uniform(30, 80), "Parrot": random.uniform(30, 100),
    }.get(pet_type, 30.0)

def _monthly_vet_cost(pet_type: str, pet_age_years: int) -> float:
    base = {
        "Dog": 60, "Cat": 40, "Fish": 5, "Bird": 20,
        "Rabbit": 30, "Hamster": 5, "Guinea pig": 15,
        "Reptile (lizard/snake)": 25, "Turtle": 15, "Horse": 300,
        "Ferret": 40, "Parrot": 35,
    }.get(pet_type, 30)
    # Older pets cost more
    age_mult = 1.0 + max(0, pet_age_years - 5) * 0.12
    return round(base * age_mult, 2)

def generate_pets_deep(age: int, living_situation: str, personality: dict,
                        financial_class: str, relationship: str, children: int) -> dict:
    agreeableness = personality["personality_agreeableness"]
    extraversion  = personality["personality_extraversion"]

    # Probability of having a pet
    pet_prob = (
        0.35
        + agreeableness * 0.20
        + (0.10 if relationship in ["Married", "Cohabiting / Living together"] else 0)
        + (0.10 if children > 0 else 0)
        - (0.15 if "dormitory" in living_situation.lower() else 0)
        - (0.10 if financial_class == "Very Poor" else 0)
    )
    has_pet = random.random() < pet_prob

    if not has_pet:
        return {
            "has_pet": False,
            "number_of_pets": 0,
            "pet_types_owned": "None",
            "primary_pet_type": "None",
            "primary_pet_breed": "None",
            "primary_pet_name_style": "None",
            "primary_pet_age_years": 0,
            "primary_pet_remaining_life_years_est": 0,
            "pet_acquisition_method": "None",
            "pet_acquisition_cost_usd": 0,
            "pet_monthly_food_cost_usd": 0,
            "pet_monthly_vet_cost_usd": 0,
            "pet_has_insurance": False,
            "pet_insurance_monthly_usd": 0,
            "pet_total_monthly_cost_usd": 0,
            "pet_total_lifetime_cost_est_usd": 0,
            "pet_training_level": "N/A",
            "pet_personality_type": "N/A",
            "pet_vaccinated_and_neutered": "N/A",
            "pet_indoor_or_outdoor": "N/A",
            "owner_considers_pet_family": False,
            "owner_has_lost_a_pet_before": random.random() < 0.3,
            "would_spend_on_emergency_vet": random.choice(["Yes", "No", "Only if affordable"]),
            "pet_social_media_presence": False,
            "reason_no_pet": random.choice(["Allergy", "Landlord restriction", "Too expensive", "Busy lifestyle", "Not interested"]),
        }

    # Pick type
    pet_type = random.choices(
        PET_TYPES[:-1],
        weights=[30, 28, 6, 7, 5, 4, 3, 4, 2, 1, 2, 8]
    )[0]

    # Breed
    breed_map = {
        "Dog": random.choice(DOG_BREEDS),
        "Cat": random.choice(CAT_BREEDS),
        "Bird": random.choice(BIRD_BREEDS),
        "Parrot": random.choice(BIRD_BREEDS),
        "Reptile (lizard/snake)": random.choice(REPTILE_BREEDS),
    }
    breed = breed_map.get(pet_type, f"Common {pet_type}")

    # Age of pet
    lifespan = _pet_avg_lifespan(pet_type)
    pet_age = random.randint(0, lifespan[1] - 1)
    remaining = max(0, lifespan[1] - pet_age)

    # Costs
    acquisition_cost = _acquisition_cost(pet_type, financial_class)
    food_cost = round(_monthly_food_cost(pet_type), 2)
    vet_cost  = _monthly_vet_cost(pet_type, pet_age)
    has_insurance = random.random() < (0.2 + (0.3 if financial_class not in ["Very Poor", "Lower Middle Class"] else 0))
    insurance_cost = round(random.uniform(10, 80), 2) if has_insurance else 0
    other_monthly = round(random.uniform(5, 50), 2)   # toys, grooming, boarding
    total_monthly = round(food_cost + vet_cost + insurance_cost + other_monthly, 2)
    total_lifetime_est = round(total_monthly * 12 * remaining + acquisition_cost, 2)

    # Number of pets
    num_pets = random.choices([1, 2, 3, 4, 5], weights=[55, 25, 12, 5, 3])[0]
    types_list = [pet_type]
    if num_pets > 1:
        extras = random.choices(PET_TYPES[:-1], k=num_pets - 1)
        types_list.extend(extras)
    types_list = list(set(types_list))

    # Name style
    name_style = random.choice(["Human name (e.g. Max, Bella)", "Food name (e.g. Mochi, Biscuit)",
                                 "Mythological", "Cute/Baby talk", "Named after celebrity",
                                 "Simple descriptor (Fluffy, Shadow)"])

    return {
        "has_pet": True,
        "number_of_pets": num_pets,
        "pet_types_owned": "; ".join(types_list),
        "primary_pet_type": pet_type,
        "primary_pet_breed": breed,
        "primary_pet_name_style": name_style,
        "primary_pet_age_years": pet_age,
        "primary_pet_remaining_life_years_est": remaining,
        "pet_acquisition_method": random.choice(ACQUISITION_METHODS),
        "pet_acquisition_cost_usd": acquisition_cost,
        "pet_monthly_food_cost_usd": food_cost,
        "pet_monthly_vet_cost_usd": vet_cost,
        "pet_has_insurance": has_insurance,
        "pet_insurance_monthly_usd": insurance_cost,
        "pet_total_monthly_cost_usd": total_monthly,
        "pet_total_lifetime_cost_est_usd": total_lifetime_est,
        "pet_training_level": random.choices(TRAINING_LEVELS, weights=[20, 35, 25, 12, 8])[0],
        "pet_personality_type": random.choice(PERSONALITY_TYPES_PET),
        "pet_vaccinated_and_neutered": random.choices(["Yes", "No", "Partial"], weights=[65, 20, 15])[0],
        "pet_indoor_or_outdoor": random.choice(["Fully indoor", "Fully outdoor", "Mixed"]),
        "owner_considers_pet_family": random.random() < 0.75,
        "owner_has_lost_a_pet_before": random.random() < 0.45,
        "would_spend_on_emergency_vet": random.choices(
            ["Yes, any amount", "Yes, up to $500", "Yes, up to $2000", "Only if affordable", "No"],
            weights=[30, 20, 20, 20, 10]
        )[0],
        "pet_social_media_presence": random.random() < 0.12,
        "reason_no_pet": "N/A",
    }