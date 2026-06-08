"""
SPIRITUALITY & BELIEF SYSTEM — DEEP VERSION
Tracks: parental religious influence, media influence on beliefs,
personal conviction depth, practice frequency per place of worship,
conservatism index, interfaith openness, dislike indexes,
conversion/doubt history, superstition, astrology, existential worldview.
"""

import random

PLACE_OF_WORSHIP = {
    "Christianity":                 "Church",
    "Islam":                        "Mosque",
    "Hinduism":                     "Temple",
    "Buddhism":                     "Temple / Monastery",
    "Judaism":                      "Synagogue",
    "Sikhism":                      "Gurdwara",
    "Atheism / Non-religious":      "None",
    "Agnosticism":                  "None",
    "Folk religion":                "Shrine / Local temple",
    "Other":                        "Place of worship",
    "Prefer not to say":            "Unknown",
}

RELIGIOUS_TEXT_ENGAGEMENT = ["Never reads", "Reads occasionally (a few times a year)",
                               "Reads monthly", "Reads weekly", "Reads daily"]
PRAYER_FREQ = ["Never", "Rarely (special occasions only)", "Monthly", "Weekly", "Daily", "Multiple times a day"]
FASTING_TYPES = ["Does not fast", "Fasts occasionally (cultural/social)", "Fasts on specific holy days",
                  "Regular fasting (weekly/monthly)", "Strict religious fasting schedule"]
PILGRIMAGE_DONE = ["No", "Once", "2–3 times", "Many times (annual)"]


def _parental_influence(age: int) -> float:
    """Older people often had stronger parental religious shaping."""
    base = random.gauss(0.55 + min(0.2, age / 300), 0.20)
    return round(max(0.0, min(1.0, base)), 3)


def _media_influence(tech_savviness: float, openness: float, age: int) -> float:
    """Younger, tech-savvy, open people are more susceptible to media shaping beliefs."""
    base = random.gauss(
        0.30 + openness * 0.2 + tech_savviness * 0.15 + (0.10 if age < 30 else -0.05),
        0.15
    )
    return round(max(0.0, min(1.0, base)), 3)


def _personal_conviction(parental_inf: float, media_inf: float, openness: float, age: int) -> float:
    """Personal conviction blends parental upbringing modulated by age/openness/media."""
    base = (
        parental_inf * 0.45
        + (1 - openness) * 0.25
        + (0.10 if age > 40 else 0)
        - media_inf * 0.10
        + random.gauss(0, 0.12)
    )
    return round(max(0.0, min(1.0, base)), 3)


def _conservatism(conviction: float, agreeableness: float, openness: float, age: int) -> float:
    """Religious/social conservatism index."""
    base = (
        conviction * 0.40
        + (1 - openness) * 0.30
        + (1 - agreeableness) * 0.10
        + (0.10 if age > 50 else -0.05 if age < 30 else 0)
        + random.gauss(0, 0.12)
    )
    return round(max(0.0, min(1.0, base)), 3)


def generate_spirituality_deep(religion: str, personality: dict, age: int) -> dict:
    openness        = personality["personality_openness"]
    agreeableness   = personality["personality_agreeableness"]
    conscientiousness = personality["personality_conscientiousness"]
    tech_savviness  = personality["tech_savviness"]
    neuroticism     = personality["personality_neuroticism"]

    parental_inf  = _parental_influence(age)
    media_inf     = _media_influence(tech_savviness, openness, age)
    conviction    = _personal_conviction(parental_inf, media_inf, openness, age)
    conservatism  = _conservatism(conviction, agreeableness, openness, age)

    # If atheist/agnostic, conviction toward non-religion is still tracked
    is_non_religious = religion in ["Atheism / Non-religious", "Agnosticism"]

    # Worship place
    pow_name = PLACE_OF_WORSHIP.get(religion, "Place of worship")

    # Visit frequency (weighted by conviction)
    if is_non_religious:
        worship_visits_per_month = 0
        worship_visit_frequency  = "Never"
    else:
        worship_visits_per_month = max(0, int(round(conviction * random.gauss(8, 2))))
        if worship_visits_per_month == 0: worship_visit_frequency = "Never"
        elif worship_visits_per_month <= 1: worship_visit_frequency = "Once a month"
        elif worship_visits_per_month <= 2: worship_visit_frequency = "Twice a month"
        elif worship_visits_per_month <= 4: worship_visit_frequency = "Weekly"
        elif worship_visits_per_month <= 8: worship_visit_frequency = "Twice a week"
        else: worship_visit_frequency = "Daily or near-daily"

    # Prayer
    if is_non_religious:
        prayer_frequency = "Never"
    else:
        prayer_frequency = random.choices(PRAYER_FREQ, weights=[
            max(1, (1 - conviction) * 30),
            max(1, (1 - conviction) * 20),
            10, 15,
            max(1, conviction * 20),
            max(1, conviction * 15),
        ])[0]

    # Religious text engagement
    text_engagement = random.choices(
        RELIGIOUS_TEXT_ENGAGEMENT,
        weights=[
            max(1, (1 - conviction) * 40),
            20, 15,
            max(1, conviction * 15),
            max(1, conviction * 10),
        ]
    )[0] if not is_non_religious else "Never reads"

    # Fasting
    fasting = random.choices(
        FASTING_TYPES,
        weights=[
            max(1, (1 - conviction) * 40),
            15, 20,
            max(1, conviction * 15),
            max(1, conviction * 10),
        ]
    )[0] if not is_non_religious else "Does not fast"

    # Pilgrimage
    pilgrimage = random.choices(
        PILGRIMAGE_DONE,
        weights=[
            max(1, (1 - conviction) * 50),
            25, 15,
            max(1, conviction * 10),
        ]
    )[0] if not is_non_religious else "No"

    # Interfaith openness: opposite of conservatism, boosted by openness
    interfaith_openness = round(max(0.0, min(1.0,
        openness * 0.50 + (1 - conservatism) * 0.30 + random.gauss(0, 0.10)
    )), 3)

    # Dislike / intolerance of other religions
    intolerance_toward_others = round(max(0.0, min(1.0,
        conservatism * 0.40 + (1 - interfaith_openness) * 0.30 + random.gauss(0, 0.10)
    )), 3)

    # Doubt / crisis of faith
    has_experienced_faith_doubt = random.random() < (
        openness * 0.35 + (0.10 if age > 25 else 0) + neuroticism * 0.15
    )
    doubt_severity = round(random.uniform(0.1, 1.0), 3) if has_experienced_faith_doubt else 0.0
    considered_conversion = random.random() < (openness * 0.20 + doubt_severity * 0.15)
    actually_converted = random.random() < 0.05 if considered_conversion else False

    # Superstition
    superstition_score = round(max(0.0, min(1.0,
        conviction * 0.30 + (1 - openness) * 0.30 + random.gauss(0, 0.12)
    )), 3)

    # Astrology / New Age beliefs
    believes_in_astrology = random.random() < (
        0.20 + (1 - openness) * 0.10 + (0.10 if religion in ["Folk religion", "Other"] else 0)
    )
    astrology_influence_on_decisions = random.choices(
        ["Not at all", "Slightly (reads horoscope for fun)", "Somewhat", "Significantly", "Completely"],
        weights=[50, 20, 15, 10, 5]
    )[0] if believes_in_astrology else "Not at all"

    # Existential orientation
    existential_orientation = random.choices(
        ["Finds deep meaning through religion",
         "Seeks meaning through philosophy/secular ethics",
         "Finds meaning through family and relationships",
         "Finds meaning through work/purpose",
         "Existentially lost / searching",
         "Does not think much about meaning"],
        weights=[
            conviction * 30,
            openness * 20,
            agreeableness * 20,
            personality["ambition_score"] * 15,
            neuroticism * 10,
            (1 - openness) * 10,
        ]
    )[0]

    # Religious practice effect on life decisions
    religion_guides_diet       = conviction > 0.5 and religion in ["Islam", "Hinduism", "Judaism", "Buddhism"] and random.random() < 0.7
    religion_guides_marriage   = conviction > 0.5 and random.random() < 0.65
    religion_guides_finances   = conviction > 0.6 and random.random() < 0.45
    religion_guides_politics   = random.random() < (conservatism * 0.55)
    religion_guides_parenting  = conviction > 0.5 and random.random() < 0.70

    # Raised vs current religion
    was_raised_religious = random.random() < (parental_inf * 0.80)
    still_follows_faith_of_upbringing = (
        random.random() < (conviction * 0.70 + (1 - openness) * 0.20)
        if was_raised_religious else False
    )

    # Community belonging through religion
    community_belonging_via_religion = round(max(0.0, min(1.0,
        conviction * 0.50 + agreeableness * 0.20 + random.gauss(0, 0.10)
    )), 3)

    # Moral framework
    moral_framework = random.choices(
        ["Divine command (religion defines right/wrong)",
         "Consequentialism (outcomes matter most)",
         "Deontological (rules/duties matter)",
         "Virtue ethics (be a good person)",
         "Situational ethics (depends on context)",
         "No structured framework"],
        weights=[
            conviction * 25,
            openness * 15,
            conscientiousness * 20,
            agreeableness * 20,
            openness * 10,
            (1 - conviction) * 10
        ]
    )[0]

    # Attitude towards secular laws vs religious laws
    prefers_religious_law = random.choices(
        ["Strongly prefer religious law", "Prefer religious law", "Neutral", "Prefer secular law", "Strongly prefer secular law"],
        weights=[
            conservatism * 20,
            conservatism * 15,
            20,
            (1 - conservatism) * 25,
            (1 - conservatism) * 20,
        ]
    )[0]

    return {
        "religion": religion,
        "place_of_worship_type": pow_name,
        "worship_visit_frequency": worship_visit_frequency,
        "worship_visits_per_month": worship_visits_per_month,
        "prayer_frequency": prayer_frequency,
        "religious_text_engagement": text_engagement,
        "fasting_practice": fasting,
        "pilgrimage_done": pilgrimage,

        # Influence indexes
        "religion_parental_influence_index": parental_inf,
        "religion_media_influence_index": media_inf,
        "personal_religious_conviction_index": conviction,
        "religious_conservatism_index": conservatism,
        "interfaith_openness_index": interfaith_openness,
        "religious_intolerance_index": intolerance_toward_others,
        "superstition_score": superstition_score,
        "community_belonging_via_religion": community_belonging_via_religion,

        # Doubt / Change
        "has_experienced_faith_doubt": has_experienced_faith_doubt,
        "doubt_severity_score": doubt_severity,
        "considered_religious_conversion": considered_conversion,
        "has_converted_religion": actually_converted,
        "was_raised_religious": was_raised_religious,
        "still_follows_faith_of_upbringing": still_follows_faith_of_upbringing,

        # Astrology
        "believes_in_astrology": believes_in_astrology,
        "astrology_influence_on_decisions": astrology_influence_on_decisions,

        # Life decisions guided by religion
        "religion_guides_diet": religion_guides_diet,
        "religion_guides_marriage_choices": religion_guides_marriage,
        "religion_guides_financial_decisions": religion_guides_finances,
        "religion_guides_political_views": religion_guides_politics,
        "religion_guides_parenting": religion_guides_parenting,

        # Worldview
        "existential_orientation": existential_orientation,
        "moral_framework": moral_framework,
        "attitude_toward_religious_law_vs_secular": prefers_religious_law,
        "religious_identity_strength": round(conviction * 0.6 + (1 - openness) * 0.2 + random.gauss(0.1, 0.1), 3),
        "talks_about_religion_publicly": random.choices(
            ["Never", "Only with close friends/family", "Occasionally", "Openly and frequently"],
            weights=[(1 - conviction) * 30, 35, 20, conviction * 15]
        )[0],
    }