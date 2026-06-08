"""
IDENTITY GENERATOR
Generates core demographic and identity attributes for a synthetic profile.
Covers: name, age, gender, ethnicity, nationality, location, marital/relationship status,
        family structure, languages, physical attributes.
"""

import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils.faker_lite import Faker

# We will instantiate Faker with multiple locales for global coverage
LOCALES = [
    "en_US", "en_GB", "en_IN", "en_AU", "en_CA",
    "de_DE", "fr_FR", "es_ES", "es_MX", "pt_BR",
    "it_IT", "nl_NL", "ru_RU", "pl_PL", "sv_SE",
    "ja_JP", "zh_CN", "ko_KR", "ar_SA", "tr_TR",
    "hi_IN", "bn_BD", "id_ID", "vi_VN", "th_TH",
    "uk_UA", "cs_CZ", "ro_RO", "hu_HU", "fi_FI",
]

ETHNICITY_GROUPS = [
    "White / Caucasian",
    "Black / African American",
    "Hispanic / Latino",
    "East Asian",
    "South Asian",
    "Southeast Asian",
    "Middle Eastern / North African",
    "Native American / Indigenous",
    "Pacific Islander",
    "Mixed / Multiracial",
    "Central Asian",
    "East African",
    "West African",
    "Southern African",
    "Caribbean",
    "Jewish",
    "Roma / Romani",
    "Slavic",
    "Nordic / Scandinavian",
    "Other",
]

ETHNICITY_LOCALE_MAP = {
    "White / Caucasian":              ["en_US", "en_GB", "de_DE", "fr_FR", "it_IT", "nl_NL", "sv_SE", "pl_PL", "cs_CZ", "ro_RO", "fi_FI", "hu_HU", "uk_UA"],
    "Black / African American":       ["en_US", "en_GB"],
    "Hispanic / Latino":              ["es_MX", "es_ES", "pt_BR"],
    "East Asian":                     ["zh_CN", "ja_JP", "ko_KR"],
    "South Asian":                    ["hi_IN", "bn_BD", "en_IN"],
    "Southeast Asian":                ["id_ID", "vi_VN", "th_TH"],
    "Middle Eastern / North African": ["ar_SA", "tr_TR"],
    "Native American / Indigenous":   ["en_US", "en_CA"],
    "Pacific Islander":               ["en_AU"],
    "Mixed / Multiracial":            ["en_US", "en_GB", "en_AU", "en_CA", "pt_BR"],
    "Central Asian":                  ["ru_RU"],
    "East African":                   ["en_GB"],
    "West African":                   ["en_GB", "fr_FR"],
    "Southern African":               ["en_GB"],
    "Caribbean":                      ["en_US", "en_GB"],
    "Jewish":                         ["en_US", "en_GB"],
    "Roma / Romani":                  ["ro_RO", "hu_HU"],
    "Slavic":                         ["ru_RU", "pl_PL", "uk_UA", "cs_CZ"],
    "Nordic / Scandinavian":          ["sv_SE", "fi_FI"],
    "Other":                          ["en_US"],
}

GENDER_OPTIONS = ["Male", "Female", "Non-binary", "Transgender Male", "Transgender Female", "Genderqueer", "Prefer not to say"]

RELATIONSHIP_STATUSES = [
    "Single",
    "In a relationship",
    "Married",
    "Divorced (once)",
    "Divorced (multiple)",
    "Widowed",
    "Separated",
    "Engaged",
    "Cohabiting / Living together",
    "In an open relationship",
    "Complicated",
    "Recently broke up",
    "Long-distance relationship",
]

SEXUAL_ORIENTATIONS = ["Heterosexual", "Homosexual", "Bisexual", "Pansexual", "Asexual", "Prefer not to say"]

LIVING_SITUATIONS = [
    "Alone",
    "With partner",
    "With family (parents)",
    "With roommates",
    "With spouse and children",
    "With spouse no children",
    "Multi-generational household",
    "Student dormitory",
    "Shared house",
    "Assisted living",
]

RELIGIONS = [
    "Christianity", "Islam", "Hinduism", "Buddhism", "Judaism",
    "Sikhism", "Atheism / Non-religious", "Agnosticism",
    "Folk religion", "Other", "Prefer not to say",
]

POLITICAL_LEANINGS = [
    "Far left", "Left", "Centre-left", "Centre",
    "Centre-right", "Right", "Far right",
    "Libertarian", "Apolitical", "Varies by issue",
]

BODY_TYPES = ["Ectomorph (Slim)", "Mesomorph (Athletic)", "Endomorph (Stocky)", "Average", "Overweight", "Obese", "Underweight"]

BLOOD_TYPES = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]


def weighted_relationship_status(age: int, gender: str) -> str:
    """Assign relationship status based on age using real-world distributions."""
    if age < 18:
        return random.choices(
            ["Single", "In a relationship"],
            weights=[85, 15]
        )[0]
    elif age < 22:
        return random.choices(
            ["Single", "In a relationship", "Engaged", "Long-distance relationship"],
            weights=[50, 35, 5, 10]
        )[0]
    elif age < 28:
        return random.choices(
            ["Single", "In a relationship", "Cohabiting / Living together", "Married", "Engaged",
             "Recently broke up", "Long-distance relationship", "In an open relationship"],
            weights=[35, 25, 15, 10, 8, 4, 2, 1]
        )[0]
    elif age < 35:
        return random.choices(
            ["Married", "In a relationship", "Single", "Cohabiting / Living together",
             "Divorced (once)", "Engaged", "Separated", "Recently broke up"],
            weights=[40, 20, 15, 12, 5, 4, 2, 2]
        )[0]
    elif age < 50:
        return random.choices(
            ["Married", "Single", "Divorced (once)", "Cohabiting / Living together",
             "Divorced (multiple)", "Separated", "Widowed", "In a relationship"],
            weights=[55, 15, 12, 8, 5, 3, 1, 1]
        )[0]
    elif age < 65:
        return random.choices(
            ["Married", "Divorced (once)", "Widowed", "Single",
             "Divorced (multiple)", "Separated", "Cohabiting / Living together"],
            weights=[55, 15, 10, 10, 5, 3, 2]
        )[0]
    else:
        return random.choices(
            ["Married", "Widowed", "Single", "Divorced (once)", "Divorced (multiple)", "Separated"],
            weights=[50, 25, 12, 8, 3, 2]
        )[0]


def generate_children_count(age: int, relationship: str, financial_class: str) -> int:
    """Children count is realistically correlated with age, relationship, and class."""
    if age < 20:
        return 0
    if relationship in ["Single", "Recently broke up", "In a relationship"] and age < 25:
        return 0

    if financial_class in ["Extremely Rich", "Generational Wealth"]:
        base_weights = [20, 35, 30, 10, 5]
    elif financial_class in ["Very Poor", "Lower Middle Class"]:
        base_weights = [15, 20, 25, 25, 15]
    else:
        base_weights = [25, 35, 25, 10, 5]

    if age < 28:
        if relationship in ["Married", "Cohabiting / Living together"]:
            return random.choices([0, 1, 2, 3, 4], weights=[50, 35, 10, 4, 1])[0]
        return 0
    elif age < 40:
        return random.choices([0, 1, 2, 3, 4], weights=base_weights)[0]
    elif age < 55:
        w = [b * 0.7 for b in base_weights]
        w[1] = base_weights[1] * 1.3
        w[2] = base_weights[2] * 1.5
        return random.choices([0, 1, 2, 3, 4], weights=w)[0]
    else:
        return random.choices([0, 1, 2, 3, 4, 5], weights=[10, 20, 30, 25, 10, 5])[0]


def generate_living_situation(age: int, relationship: str) -> str:
    if age < 22 and relationship == "Single":
        return random.choices(
            ["With family (parents)", "Student dormitory", "With roommates", "Alone"],
            weights=[55, 20, 20, 5]
        )[0]
    if relationship in ["Married", "Cohabiting / Living together", "Engaged"]:
        return random.choices(
            ["With spouse and children", "With spouse no children", "Multi-generational household"],
            weights=[55, 35, 10]
        )[0]
    if relationship in ["Divorced (once)", "Divorced (multiple)", "Separated", "Widowed"]:
        return random.choices(
            ["Alone", "With family (parents)", "With roommates", "With spouse and children"],
            weights=[50, 20, 15, 15]
        )[0]
    if age > 70:
        return random.choices(
            ["Alone", "With spouse and children", "Assisted living", "Multi-generational household"],
            weights=[30, 40, 15, 15]
        )[0]
    return random.choices(
        ["Alone", "With roommates", "With family (parents)", "With partner"],
        weights=[40, 25, 20, 15]
    )[0]


def generate_identity(age: int, gender: str, ethnicity: str, financial_class: str) -> dict:
    locale = random.choice(ETHNICITY_LOCALE_MAP.get(ethnicity, ["en_US"]))
    fake = Faker(locale)
    Faker.seed(random.randint(0, 999999))

    if gender in ["Male", "Transgender Male"]:
        name = fake.name_male()
    elif gender in ["Female", "Transgender Female"]:
        name = fake.name_female()
    else:
        name = fake.name()

    relationship = weighted_relationship_status(age, gender)
    children = generate_children_count(age, relationship, financial_class)
    living = generate_living_situation(age, relationship)

    # Siblings: slightly correlated with class (poorer = slightly more siblings on avg)
    if financial_class in ["Very Poor", "Lower Middle Class"]:
        siblings = random.choices([0, 1, 2, 3, 4, 5], weights=[5, 15, 25, 30, 15, 10])[0]
    else:
        siblings = random.choices([0, 1, 2, 3, 4, 5], weights=[15, 30, 30, 15, 7, 3])[0]

    # Birth order
    if siblings == 0:
        birth_order = "Only child"
    else:
        birth_order = random.choice(["Eldest", "Middle", "Youngest"])

    # Languages
    num_languages = random.choices([1, 2, 3, 4], weights=[50, 30, 15, 5])[0]
    try:
        lang = fake.language_name()
    except Exception:
        lang = "English"
    languages = list(set([lang] + [Faker(random.choice(LOCALES)).language_name() for _ in range(num_languages - 1)]))

    nationality = fake.country()
    city = fake.city()
    country = fake.country()

    # Physical
    if gender == "Male":
        height_cm = round(random.gauss(175, 8), 1)
        weight_kg = round(random.gauss(78, 12), 1)
    elif gender == "Female":
        height_cm = round(random.gauss(163, 7), 1)
        weight_kg = round(random.gauss(65, 11), 1)
    else:
        height_cm = round(random.gauss(169, 9), 1)
        weight_kg = round(random.gauss(70, 12), 1)

    bmi = round(weight_kg / ((height_cm / 100) ** 2), 1)
    body_type = (
        "Underweight" if bmi < 18.5 else
        "Ectomorph (Slim)" if bmi < 21 else
        "Average" if bmi < 25 else
        "Mesomorph (Athletic)" if bmi < 27 else
        "Overweight" if bmi < 30 else
        "Obese"
    )

    sexual_orientation = random.choices(
        SEXUAL_ORIENTATIONS,
        weights=[70, 7, 10, 5, 4, 4]
    )[0]

    # Political leaning correlates weakly with age and education (handled later)
    political = random.choice(POLITICAL_LEANINGS)

    # Religion correlates with ethnicity
    religion_map = {
        "South Asian": ["Hinduism", "Islam", "Sikhism", "Christianity", "Buddhism", "Atheism / Non-religious"],
        "East Asian": ["Buddhism", "Atheism / Non-religious", "Christianity", "Folk religion"],
        "Middle Eastern / North African": ["Islam", "Christianity", "Atheism / Non-religious"],
        "Hispanic / Latino": ["Christianity", "Atheism / Non-religious", "Other"],
        "Jewish": ["Judaism", "Atheism / Non-religious", "Christianity"],
        "White / Caucasian": ["Christianity", "Atheism / Non-religious", "Agnosticism", "Other"],
        "Black / African American": ["Christianity", "Islam", "Atheism / Non-religious"],
        "Southeast Asian": ["Buddhism", "Islam", "Christianity", "Hinduism", "Folk religion"],
    }
    rel_choices = religion_map.get(ethnicity, RELIGIONS)
    religion = random.choice(rel_choices)

    return {
        "full_name": name,
        "age": age,
        "gender": gender,
        "ethnicity": ethnicity,
        "sexual_orientation": sexual_orientation,
        "nationality": nationality,
        "city": city,
        "country_of_residence": country,
        "relationship_status": relationship,
        "number_of_children": children,
        "number_of_siblings": siblings,
        "birth_order": birth_order,
        "living_situation": living,
        "primary_language": languages[0] if languages else "English",
        "languages_spoken": "; ".join(languages),
        "religion": religion,
        "political_leaning": political,
        "height_cm": max(140, min(220, height_cm)),
        "weight_kg": max(35, min(200, weight_kg)),
        "bmi": bmi,
        "body_type": body_type,
        "blood_type": random.choice(BLOOD_TYPES),
        "has_disability": random.choices(["Yes", "No"], weights=[15, 85])[0],
        "is_immigrant": random.choices(["Yes", "No"], weights=[20, 80])[0],
        "generation": (
            "Gen Alpha (2013–)" if age < 13 else
            "Gen Z (1997–2012)" if age < 28 else
            "Millennial (1981–1996)" if age < 45 else
            "Gen X (1965–1980)" if age < 61 else
            "Baby Boomer (1946–1964)" if age < 80 else
            "Silent Generation (pre-1946)"
        ),
    }