"""
CHILDHOOD ENVIRONMENT & UPBRINGING DOMAIN
Models early-life conditions that shape adult behavior.
Patterns wired in:
  strict parenting       → risk aversion, lower impulsiveness
  financial instability  → savings obsession, scarcity mindset
  emotional neglect      → validation-seeking, attachment issues
  early responsibility   → maturity, productivity
  luxury exposure        → normalised high spending
  high academic pressure → ambition or burnout depending on neuroticism
Correlates downstream with: personality, finance, relationships, shopping, career.
"""
import random

PARENTING_STYLES_CHILDHOOD = [
    "Authoritative (warm + firm boundaries)",
    "Authoritarian (strict, punishment-focused)",
    "Permissive (few rules, very lenient)",
    "Neglectful / Uninvolved",
    "Helicopter (overprotective)",
    "Mixed / Inconsistent",
]

FAMILY_DECISION_STYLES = [
    "Father-dominated",
    "Mother-dominated",
    "Mutually democratic",
    "Child's opinion considered",
    "Authoritarian (no child input)",
    "Chaotic / no clear structure",
]

REWARD_PUNISHMENT_STYLES = [
    "Praise and reward-based",
    "Punishment and fear-based",
    "Balanced praise and consequence",
    "Emotional withdrawal",
    "Comparison to siblings/peers",
    "Mostly ignored (low engagement)",
]

CHILDHOOD_LOCATIONS = ["Urban (major city)", "Suburban", "Semi-urban", "Rural / Village", "Multiple (moved often)"]


def generate_childhood(age: int, financial_class: str, personality: dict) -> dict:
    neuroticism       = personality["personality_neuroticism"]
    conscientiousness = personality["personality_conscientiousness"]
    openness          = personality["personality_openness"]
    agreeableness     = personality["personality_agreeableness"]
    impulsiveness     = personality["impulsiveness"]
    ambition          = personality["ambition_score"]

    # ── Childhood financial condition ─────────────────────────────────────────
    # Weakly correlated with current class (upward/downward mobility is real)
    childhood_class_shift = random.choices([-2, -1, 0, 1, 2], weights=[5, 15, 55, 18, 7])[0]
    class_order = ["Very Poor", "Lower Middle Class", "Middle Class",
                   "Upper Middle Class", "Upper Class", "Rich", "Extremely Rich", "Generational Wealth"]
    current_idx = class_order.index(financial_class) if financial_class in class_order else 2
    child_idx   = max(0, min(len(class_order) - 1, current_idx + childhood_class_shift))
    childhood_financial_condition = class_order[child_idx]

    financially_unstable_childhood = childhood_financial_condition in ["Very Poor", "Lower Middle Class"]

    # ── Parenting style ───────────────────────────────────────────────────────
    # Conscientiousness and low neuroticism in adults correlate with authoritative parenting received
    parenting_weights = [
        max(1, agreeableness * 20 + (1 - neuroticism) * 15),  # Authoritative
        max(1, (1 - agreeableness) * 20 + neuroticism * 10),  # Authoritarian
        max(1, (1 - conscientiousness) * 15),                 # Permissive
        max(1, neuroticism * 10),                             # Neglectful
        max(1, conscientiousness * 10),                       # Helicopter
        15,                                                   # Mixed
    ]
    parenting_style = random.choices(PARENTING_STYLES_CHILDHOOD, weights=parenting_weights)[0]

    strict_parenting = parenting_style in ["Authoritarian (strict, punishment-focused)", "Helicopter (overprotective)"]
    emotional_neglect = parenting_style in ["Neglectful / Uninvolved", "Authoritarian (strict, punishment-focused)"]

    # ── Emotional support ─────────────────────────────────────────────────────
    emotional_support_received = round(min(10, max(1, random.gauss(
        8 - neuroticism * 3
        - (2 if emotional_neglect else 0)
        + (1 if parenting_style == "Authoritative (warm + firm boundaries)" else 0),
        1.5
    ))), 1)

    parents_fought_frequently = random.random() < (
        0.10
        + (0.25 if financially_unstable_childhood else 0)
        + neuroticism * 0.20
    )

    # ── Academic pressure ─────────────────────────────────────────────────────
    academic_pressure_level = random.choices(
        ["Very low", "Low", "Moderate", "High", "Extreme"],
        weights=[
            max(1, (1 - ambition) * 20),
            20, 30,
            max(1, ambition * 20 + (1 if childhood_financial_condition in ["Middle Class", "Upper Middle Class"] else 0) * 5),
            max(1, ambition * 10 + (1 if childhood_financial_condition in ["Upper Class", "Rich", "Extremely Rich", "Generational Wealth"] else 0) * 10),
        ]
    )[0]

    # ── Stability ─────────────────────────────────────────────────────────────
    childhood_stability_score = round(min(10, max(1, random.gauss(
        7
        - (2 if financially_unstable_childhood else 0)
        - (1 if parents_fought_frequently else 0)
        - neuroticism * 1.5,
        1.5
    ))), 1)

    # ── Luxury exposure ───────────────────────────────────────────────────────
    luxury_exposure_score = round(min(10, max(0, random.gauss(
        {"Very Poor": 0.5, "Lower Middle Class": 2, "Middle Class": 4,
         "Upper Middle Class": 6, "Upper Class": 8, "Rich": 9,
         "Extremely Rich": 9.5, "Generational Wealth": 10}.get(childhood_financial_condition, 4), 1.2
    ))), 1)

    normalised_high_spending = luxury_exposure_score >= 7

    # ── Independence ─────────────────────────────────────────────────────────
    # Children in poor families take responsibility earlier
    first_responsibility_age = random.choices(
        [5, 7, 8, 10, 12, 14, 16, 18],
        weights=[
            5 if financially_unstable_childhood else 1,
            10 if financially_unstable_childhood else 3,
            15, 20, 20,
            15 if strict_parenting else 10,
            10 if not strict_parenting else 5,
            5,
        ]
    )[0]

    independence_level = round(min(10, max(1, random.gauss(
        5
        + (2 if financially_unstable_childhood else 0)
        - (1 if parenting_style == "Helicopter (overprotective)" else 0)
        + (1 if parenting_style == "Neglectful / Uninvolved" else 0),
        1.5
    ))), 1)

    # ── Sibling dynamics ─────────────────────────────────────────────────────
    sibling_comparison_frequency = random.choices(
        ["Never", "Rarely", "Occasionally", "Frequently", "Constantly"],
        weights=[25, 20, 25, 18, 12]
    )[0]
    if parenting_style in ["Authoritarian (strict, punishment-focused)"]:
        sibling_comparison_frequency = random.choices(
            ["Never", "Rarely", "Occasionally", "Frequently", "Constantly"],
            weights=[5, 10, 20, 35, 30]
        )[0]

    # ── Family mobility ───────────────────────────────────────────────────────
    family_moves_in_childhood = random.choices([0, 1, 2, 3, 5, 8],
                                                weights=[35, 25, 18, 12, 7, 3])[0]
    family_mobility = (
        "Highly mobile (moved 5+ times)" if family_moves_in_childhood >= 5 else
        "Mobile (2–4 moves)"             if family_moves_in_childhood >= 2 else
        "One relocation"                 if family_moves_in_childhood == 1 else
        "Stable (never moved)"
    )

    # ── Childhood trauma ─────────────────────────────────────────────────────
    trauma_prob = (
        0.05
        + (0.20 if emotional_neglect else 0)
        + (0.15 if parents_fought_frequently else 0)
        + (0.10 if financially_unstable_childhood else 0)
        + neuroticism * 0.10
    )
    childhood_trauma_exposure = random.random() < trauma_prob
    trauma_type = random.choice([
        "Parental divorce", "Domestic violence witnessed", "Parental addiction",
        "Bullying (severe)", "Bereavement (early loss)", "Abuse (physical/emotional)",
        "Poverty/food insecurity", "Community violence", "None",
    ]) if childhood_trauma_exposure else "None"

    # ── Reward/punishment style ───────────────────────────────────────────────
    reward_style = random.choices(REWARD_PUNISHMENT_STYLES, weights=[25, 20, 25, 10, 12, 8])[0]

    # ── Urban/rural upbringing ────────────────────────────────────────────────
    upbringing_location = random.choices(
        CHILDHOOD_LOCATIONS,
        weights=[30, 25, 15, 20, 10]
    )[0]

    # ── Family decision style ─────────────────────────────────────────────────
    family_decision_style = random.choice(FAMILY_DECISION_STYLES)

    # ── Downstream behavioral patterns (derived flags) ────────────────────────
    # These are logical inferences seeded from childhood conditions
    risk_aversion_from_upbringing = strict_parenting or financially_unstable_childhood
    savings_obsession_tendency    = financially_unstable_childhood and random.random() < 0.65
    validation_seeking_tendency   = (emotional_neglect and random.random() < 0.60) or \
                                     (reward_style == "Comparison to siblings/peers" and random.random() < 0.45)
    high_achiever_pressure_origin = academic_pressure_level in ["High", "Extreme"]
    people_pleaser_tendency       = (emotional_neglect or reward_style == "Praise and reward-based") \
                                     and random.random() < 0.50
    distrust_authority_tendency   = parenting_style in ["Authoritarian (strict, punishment-focused)",
                                                          "Neglectful / Uninvolved"] \
                                     and random.random() < 0.45

    return {
        # Financial
        "childhood_financial_condition":    childhood_financial_condition,
        "financially_unstable_childhood":   financially_unstable_childhood,
        "luxury_exposure_in_childhood_score": luxury_exposure_score,
        "normalised_high_spending_mindset": normalised_high_spending,

        # Parenting
        "childhood_parenting_style":        parenting_style,
        "strict_parenting":                 strict_parenting,
        "emotional_support_received_score": emotional_support_received,
        "parents_fought_frequently":        parents_fought_frequently,
        "family_decision_making_style":     family_decision_style,
        "reward_punishment_style":          reward_style,
        "sibling_comparison_frequency":     sibling_comparison_frequency,

        # Academic & pressure
        "childhood_academic_pressure":      academic_pressure_level,
        "high_achiever_origin_from_pressure": high_achiever_pressure_origin,

        # Stability & environment
        "childhood_stability_score":        childhood_stability_score,
        "upbringing_location":              upbringing_location,
        "family_mobility":                  family_mobility,
        "family_moves_in_childhood":        family_moves_in_childhood,

        # Independence
        "first_major_responsibility_age":   first_responsibility_age,
        "childhood_independence_level":     independence_level,

        # Trauma
        "childhood_trauma_exposure":        childhood_trauma_exposure,
        "childhood_trauma_type":            trauma_type,

        # Derived behavioral patterns
        "risk_aversion_from_upbringing":    risk_aversion_from_upbringing,
        "savings_obsession_tendency":       savings_obsession_tendency,
        "validation_seeking_tendency":      validation_seeking_tendency,
        "people_pleaser_tendency":          people_pleaser_tendency,
        "distrust_authority_tendency":      distrust_authority_tendency,
        "emotional_neglect_in_childhood":   emotional_neglect,
    }
