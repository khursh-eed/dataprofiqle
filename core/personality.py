"""
PERSONALITY ENGINE
Generates the Big Five personality traits + custom behavioral scores.
These scores DRIVE most downstream domain-level attributes.

Big Five: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism (OCEAN)
Custom:   Impulsiveness, Risk Tolerance, Empathy, Ambition, Creativity, Tech Savviness
"""

import random
import math


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, value))


def gauss_clamped(mean: float, std: float) -> float:
    return clamp(random.gauss(mean, std))


def generate_personality(age: int, financial_class: str, education: str, gender: str) -> dict:
    """
    Generate personality traits.
    Some weak real-world correlations are modeled:
    - Conscientiousness rises with age
    - Neuroticism slightly higher in females (not deterministic, just weighted)
    - Openness correlates with education
    - Impulsiveness declines with age
    - Ambition higher in younger adults and educated people
    """

    # Base Big Five (0–1 scale)
    openness = gauss_clamped(
        0.5 + 0.1 * (education in ["Master's degree", "PhD / Doctorate", "Professional degree (MD, JD, MBA)"]) * 1,
        0.18
    )
    conscientiousness = gauss_clamped(
        0.4 + min(0.3, age / 200),  # rises with age, peaks around 60
        0.17
    )
    extraversion = gauss_clamped(0.5, 0.2)
    agreeableness = gauss_clamped(0.55, 0.18)
    neuroticism = gauss_clamped(
        0.5 + (0.05 if gender in ["Female", "Transgender Female"] else 0),
        0.18
    )

    # Custom traits derived from / correlated with Big Five
    impulsiveness = clamp(
        0.7 - age / 200 + (1 - conscientiousness) * 0.4 + random.gauss(0, 0.1)
    )
    risk_tolerance = clamp(
        openness * 0.5 + (1 - neuroticism) * 0.3 + (0.1 if age < 30 else -0.05) + random.gauss(0, 0.1)
    )
    empathy = clamp(agreeableness * 0.6 + random.gauss(0.1, 0.1))
    ambition = clamp(
        0.4 + (0.15 if age < 40 else -0.1) +
        0.2 * (financial_class in ["Middle Class", "Upper Middle Class", "Upper Class"]) +
        extraversion * 0.15 + random.gauss(0, 0.1)
    )
    creativity = clamp(openness * 0.6 + extraversion * 0.2 + random.gauss(0, 0.1))
    tech_savviness = clamp(
        0.8 - (age / 200) +
        0.2 * (education in ["Bachelor's degree", "Postgraduate diploma", "Master's degree", "PhD / Doctorate"]) +
        random.gauss(0, 0.12)
    )
    social_influence = clamp(extraversion * 0.5 + agreeableness * 0.3 + random.gauss(0, 0.1))
    stubbornness = clamp(1 - agreeableness + random.gauss(0, 0.1))
    patience = clamp((1 - impulsiveness) * 0.6 + conscientiousness * 0.3 + random.gauss(0, 0.1))
    optimism = clamp((1 - neuroticism) * 0.7 + agreeableness * 0.2 + random.gauss(0, 0.1))
    self_discipline = clamp(conscientiousness * 0.7 + (1 - impulsiveness) * 0.2 + random.gauss(0, 0.1))
    curiosity = clamp(openness * 0.8 + extraversion * 0.1 + random.gauss(0, 0.1))
    competitiveness = clamp(ambition * 0.5 + extraversion * 0.3 + random.gauss(0, 0.1))
    envy_tendency = clamp(neuroticism * 0.4 + (1 - agreeableness) * 0.3 + random.gauss(0, 0.1))
    generosity = clamp(agreeableness * 0.6 + empathy * 0.3 + random.gauss(0, 0.1))
    stress_resilience = clamp((1 - neuroticism) * 0.7 + self_discipline * 0.2 + random.gauss(0, 0.1))
    adventure_seeking = clamp(openness * 0.5 + risk_tolerance * 0.3 + extraversion * 0.1 + random.gauss(0, 0.1))

    def _label(score: float) -> str:
        if score < 0.2: return "Very Low"
        elif score < 0.4: return "Low"
        elif score < 0.6: return "Medium"
        elif score < 0.8: return "High"
        else: return "Very High"

    def _r(x): return round(x, 3)

    return {
        # Big Five
        "personality_openness": _r(openness),
        "personality_conscientiousness": _r(conscientiousness),
        "personality_extraversion": _r(extraversion),
        "personality_agreeableness": _r(agreeableness),
        "personality_neuroticism": _r(neuroticism),

        # Derived custom traits
        "impulsiveness": _r(impulsiveness),
        "risk_tolerance": _r(risk_tolerance),
        "empathy_score": _r(empathy),
        "ambition_score": _r(ambition),
        "creativity_score": _r(creativity),
        "tech_savviness": _r(tech_savviness),
        "social_influence_score": _r(social_influence),
        "stubbornness": _r(stubbornness),
        "patience_score": _r(patience),
        "optimism_score": _r(optimism),
        "self_discipline": _r(self_discipline),
        "curiosity_score": _r(curiosity),
        "competitiveness": _r(competitiveness),
        "envy_tendency": _r(envy_tendency),
        "generosity_score": _r(generosity),
        "stress_resilience": _r(stress_resilience),
        "adventure_seeking": _r(adventure_seeking),

        # Categorical summaries
        "introvert_extrovert": "Extrovert" if extraversion > 0.6 else ("Introvert" if extraversion < 0.4 else "Ambivert"),
        "decision_style": random.choices(
            ["Analytical", "Intuitive", "Impulsive", "Collaborative"],
            weights=[
                conscientiousness * 30,
                openness * 25,
                impulsiveness * 25,
                agreeableness * 20
            ]
        )[0],
        "conflict_style": random.choices(
            ["Avoider", "Confrontational", "Mediator", "Passive-Aggressive"],
            weights=[
                (1 - extraversion) * 30,
                stubbornness * 25,
                agreeableness * 30,
                neuroticism * 15
            ]
        )[0],
    }