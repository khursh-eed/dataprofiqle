"""
RELATIONSHIPS & SOCIAL LIFE — DEEP DOMAIN
Romantic history, friendship patterns, family dynamics, social anxiety,
networking behaviour, online dating, breakup history, loneliness, support systems.
"""
import random

LOVE_LANGUAGES = ["Words of Affirmation","Acts of Service","Receiving Gifts","Quality Time","Physical Touch"]
ATTACHMENT_STYLES = ["Secure","Anxious-preoccupied","Dismissive-avoidant","Fearful-avoidant"]
CONFLICT_STYLES = ["Collaborative","Compromising","Avoiding","Competing","Accommodating"]
BREAKUP_CAUSES = ["Grew apart","Cheating (their side)","Cheating (my side)","Long distance",
                   "Family disapproval","Financial stress","Incompatible values","Abuse",
                   "Communication breakdown","Career conflict","Never broken up"]

def generate_relationships_deep(age: int, relationship: str, personality: dict,
                                 gender: str, children: int) -> dict:
    extraversion = personality["personality_extraversion"]
    agreeableness = personality["personality_agreeableness"]
    neuroticism = personality["personality_neuroticism"]
    openness = personality["personality_openness"]
    impulsiveness = personality["impulsiveness"]

    # ── Romantic history ────────────────────────────────────────────────────
    if age < 16:
        past_relationships = 0
    elif age < 22:
        past_relationships = random.choices([0,1,2,3], weights=[30,35,25,10])[0]
    elif age < 35:
        past_relationships = random.choices([0,1,2,3,4,5,6], weights=[5,15,25,25,15,10,5])[0]
    else:
        past_relationships = random.choices([1,2,3,4,5,6,7,8,10], weights=[5,10,20,22,18,12,7,4,2])[0]

    longest_rel_months = 0 if past_relationships == 0 else random.choices(
        [1,3,6,12,24,36,60,84,120,180],
        weights=[5,8,12,18,20,15,10,6,4,2]
    )[0]

    breakup_main_cause = random.choice(BREAKUP_CAUSES) if past_relationships > 0 else "Never broken up"
    initiated_breakup_pct = random.choices([0,25,50,75,100], weights=[10,20,30,20,20])[0] if past_relationships > 0 else 0

    # Uses dating apps
    uses_dating_apps = random.random() < (
        0.05 + (0.45 if relationship == "Single" else 0.05) + (0.2 if age < 35 else 0)
    )
    dating_apps_used = random.sample(["Tinder","Bumble","Hinge","OkCupid","Match","Grindr",
                                       "Badoo","Coffee Meets Bagel","Her","Shaadi","Jeevansathi"],
                                      k=random.randint(1,3)) if uses_dating_apps else []
    dates_per_month_from_app = random.choices([0,1,2,3,5],
                                               weights=[30,30,20,12,8])[0] if uses_dating_apps else 0

    # Attachment & Love language
    attachment = random.choices(
        ATTACHMENT_STYLES,
        weights=[max(1,agreeableness*40 + (1-neuroticism)*20),
                 max(1,neuroticism*30),
                 max(1,(1-agreeableness)*25),
                 max(1,neuroticism*15)]
    )[0]
    love_language = random.choices(LOVE_LANGUAGES, weights=[20,20,10,30,20])[0]
    conflict_style = random.choices(
        CONFLICT_STYLES,
        weights=[agreeableness*25, agreeableness*20, (1-extraversion)*20,
                 (1-agreeableness)*20, agreeableness*15]
    )[0]

    # Current relationship quality
    if relationship in ["Married","Cohabiting / Living together","In a relationship"]:
        rel_satisfaction = round(random.gauss(7.0, 1.5), 1)
        arguments_per_month = random.choices([0,1,2,3,5,8,10], weights=[10,20,25,20,15,7,3])[0]
        considers_breakup = random.random() < (neuroticism*0.15 + (1-rel_satisfaction/10)*0.3)
        partner_employed = random.choices(["Yes","No","Part-time"], weights=[70,15,15])[0]
    else:
        rel_satisfaction = round(random.gauss(5.0, 2.0), 1)
        arguments_per_month = 0
        considers_breakup = False
        partner_employed = "N/A"

    # Jealousy
    jealousy = round(min(10, max(1, random.gauss(neuroticism*7 + 2, 1.5))), 1)
    trust_in_partner = round(min(10, max(1, random.gauss((1-neuroticism)*8 + 1, 1.5))), 1)

    # Social circle depth
    close_friends = random.choices([0,1,2,3,4,5,6,8,10], weights=[5,10,15,20,20,15,8,5,2])[0]
    acquaintances  = random.choices([5,10,20,50,100,200], weights=[10,15,25,25,15,10])[0]
    keeps_in_touch_exes = random.choices(["Yes, all of them","Some","None","Never had any"],
                                          weights=[10,30,50,10])[0]
    has_best_friend = random.random() < 0.75
    years_knowing_best_friend = random.randint(1, min(age, 40)) if has_best_friend and age > 5 else 0

    # Family relationships
    relationship_with_mother = random.choices(["Very close","Close","Neutral","Strained","Estranged","Deceased"],
                                               weights=[30,25,20,12,8,5])[0]
    relationship_with_father = random.choices(["Very close","Close","Neutral","Strained","Estranged","Deceased","Never met"],
                                               weights=[25,22,20,14,10,5,4])[0]
    calls_parents_frequency  = random.choices(["Daily","Weekly","Monthly","Rarely","Never"],
                                               weights=[20,35,25,15,5])[0]

    # Networking
    attends_networking_events = random.random() < (personality["ambition_score"]*0.4 + extraversion*0.2)
    linkedin_active = random.random() < (personality["ambition_score"]*0.5 + (0.2 if age > 22 else 0))
    professional_network_size = random.choices([0,10,50,100,300,500,1000,5000],
                                                weights=[5,10,20,25,20,12,6,2])[0]

    # Loneliness
    loneliness = round(min(10, max(1, random.gauss(
        8 - extraversion*4 - agreeableness*2 + neuroticism*2
        + (2 if relationship == "Single" else 0)
        + (1 if close_friends < 2 else 0), 1
    ))), 1)

    # Support system
    has_support_system = close_friends >= 2 and relationship not in ["Single","Recently broke up"]
    emotional_support_sources = random.sample(
        ["Partner","Best friend","Parents","Siblings","Therapist","Online community","Coworkers","Mentor","No one"],
        k=random.randint(1, 4)
    )

    return {
        # Romantic history
        "past_relationships_count": past_relationships,
        "longest_relationship_months": longest_rel_months,
        "main_breakup_cause": breakup_main_cause,
        "initiated_breakups_pct": initiated_breakup_pct,
        "has_cheated_in_past": random.choices(["Yes","No","Prefer not to say"], weights=[12,78,10])[0],
        "been_cheated_on": random.choices(["Yes","No","Not sure"], weights=[25,65,10])[0],

        # Dating apps
        "uses_dating_apps": uses_dating_apps,
        "dating_apps_used": "; ".join(dating_apps_used) if dating_apps_used else "None",
        "dates_per_month_from_app": dates_per_month_from_app,

        # Attachment & style
        "attachment_style": attachment,
        "love_language": love_language,
        "conflict_resolution_style": conflict_style,
        "jealousy_score": jealousy,
        "trust_in_partner_score": trust_in_partner,

        # Current relationship quality
        "relationship_satisfaction_score": round(rel_satisfaction, 1),
        "arguments_per_month_with_partner": arguments_per_month,
        "considers_ending_relationship": considers_breakup,
        "partner_employment_status": partner_employed,

        # Social circle
        "number_of_close_friends": close_friends,
        "number_of_acquaintances": acquaintances,
        "has_best_friend": has_best_friend,
        "years_knowing_best_friend": years_knowing_best_friend,
        "keeps_in_touch_with_exes": keeps_in_touch_exes,
        "loneliness_score": loneliness,
        "has_strong_support_system": has_support_system,
        "emotional_support_sources": "; ".join(emotional_support_sources),

        # Family
        "relationship_with_mother": relationship_with_mother,
        "relationship_with_father": relationship_with_father,
        "calls_parents_frequency": calls_parents_frequency,
        "grew_up_with_both_parents": random.choices(["Yes","No – single parent","No – other guardian"],
                                                      weights=[65,25,10])[0],
        "family_history_of_mental_illness": random.random() < 0.25,
        "family_history_of_addiction": random.random() < 0.20,

        # Networking
        "attends_networking_events": attends_networking_events,
        "linkedin_active": linkedin_active,
        "professional_network_size": professional_network_size,
        "mentors_others": random.random() < 0.15 if age > 28 else False,
        "has_mentor": random.random() < (personality["ambition_score"]*0.4),
    }