# """
# HEALTH & LIFESTYLE DOMAIN
# Generates: physical health, mental health, diet, exercise, sleep, addictions,
# medical conditions. Correlates with age, BMI, financial class, personality.
# """

# import random

# DIET_TYPES = ["Omnivore", "Vegetarian", "Vegan", "Pescatarian", "Keto", "Paleo", "Gluten-free", "Intermittent fasting", "Halal", "Kosher", "No specific diet", "Flexitarian"]

# EXERCISE_TYPES = ["Gym / Weight training", "Running", "Yoga", "Swimming", "Cycling", "CrossFit", "Team sports", "Martial arts", "Walking only", "No exercise", "Home workouts", "Dance", "Hiking"]

# SLEEP_QUALITY = ["Excellent", "Good", "Average", "Poor", "Very Poor", "Insomnia"]

# COMMON_CONDITIONS = [
#     "Hypertension", "Diabetes Type 2", "Asthma", "Depression", "Anxiety disorder",
#     "Arthritis", "Obesity", "High cholesterol", "GERD / Acid reflux",
#     "Thyroid disorder", "PCOS", "Chronic back pain", "Migraine", "ADHD",
#     "Sleep apnea", "IBS", "Eczema / Psoriasis", "None",
# ]

# def generate_health(age: int, bmi: float, financial_class: str,
#                     personality: dict, gender: str) -> dict:
#     neuroticism = personality["personality_neuroticism"]
#     conscientiousness = personality["personality_conscientiousness"]
#     self_discipline = personality["self_discipline"]
#     stress_resilience = personality["stress_resilience"]
#     adventure = personality["adventure_seeking"]

#     # Overall health score (1-10): better for richer, younger, lower BMI, higher discipline
#     health_base = (
#         9.0
#         - (age / 100) * 3.0
#         - max(0, (bmi - 25) / 20)
#         + conscientiousness * 1.5
#         - neuroticism * 0.8
#         + {"Very Poor": -1.5, "Lower Middle Class": -0.8, "Middle Class": 0,
#            "Upper Middle Class": 0.5, "Upper Class": 1.0, "Rich": 1.2,
#            "Extremely Rich": 1.5, "Generational Wealth": 1.3}.get(financial_class, 0)
#     )
#     overall_health = round(min(10, max(1, random.gauss(health_base, 0.8))), 1)

#     # Mental health score
#     mental_base = (
#         8.0
#         - neuroticism * 3.0
#         + stress_resilience * 2.0
#         - (age > 50) * 0.5
#         + {"Very Poor": -2, "Lower Middle Class": -1, "Middle Class": 0,
#            "Upper Middle Class": 0.5, "Upper Class": 0.8}.get(financial_class, 0)
#     )
#     mental_health = round(min(10, max(1, random.gauss(mental_base, 1.0))), 1)

#     # Exercise frequency (days/week)
#     if self_discipline > 0.7:
#         ex_days = random.choices([0, 1, 2, 3, 4, 5, 6, 7], weights=[5, 5, 10, 20, 25, 20, 10, 5])[0]
#     elif self_discipline > 0.4:
#         ex_days = random.choices([0, 1, 2, 3, 4, 5, 6, 7], weights=[15, 15, 20, 20, 15, 10, 4, 1])[0]
#     else:
#         ex_days = random.choices([0, 1, 2, 3, 4, 5, 6, 7], weights=[35, 25, 20, 10, 5, 3, 1, 1])[0]

#     exercise_type = random.choice(EXERCISE_TYPES) if ex_days > 0 else "No exercise"

#     # Diet type: correlates with class (richer = more organic/specific)
#     if financial_class in ["Very Poor", "Lower Middle Class"]:
#         diet = random.choices(DIET_TYPES, weights=[50, 10, 3, 5, 2, 2, 3, 3, 5, 2, 14, 1])[0]
#     elif financial_class in ["Upper Class", "Rich", "Extremely Rich", "Generational Wealth"]:
#         diet = random.choices(DIET_TYPES, weights=[20, 12, 10, 8, 8, 5, 5, 8, 5, 5, 8, 6])[0]
#     else:
#         diet = random.choices(DIET_TYPES, weights=[35, 12, 5, 6, 5, 3, 4, 5, 6, 3, 13, 3])[0]

#     # Sleep hours
#     if age < 18:
#         sleep_hours = round(random.gauss(9, 1), 1)
#     elif age < 65:
#         sleep_hours = round(random.gauss(7, 1.2), 1)
#     else:
#         sleep_hours = round(random.gauss(7.5, 1.3), 1)
#     sleep_hours = round(min(12, max(3, sleep_hours)), 1)

#     sleep_quality = random.choices(
#         SLEEP_QUALITY,
#         weights=[
#             max(1, stress_resilience * 25),
#             20,
#             20,
#             max(1, neuroticism * 20),
#             max(1, neuroticism * 10),
#             max(1, neuroticism * 5),
#         ]
#     )[0]

#     # Smoking / Alcohol / Drugs: weakly correlated with impulsiveness and class
#     impulsiveness = personality["impulsiveness"]
#     smokes = random.random() < (0.1 + impulsiveness * 0.25 - conscientiousness * 0.1)
#     smoke_freq = random.choice(["Daily", "Occasionally", "Rarely"]) if smokes else "Never"

#     drinks_alcohol = random.random() < (0.3 + impulsiveness * 0.2 + adventure * 0.1)
#     alcohol_freq = random.choice(["Daily", "Several times/week", "Weekly", "Monthly", "Rarely"]) if drinks_alcohol else "Never"

#     uses_recreational_drugs = random.random() < (0.05 + impulsiveness * 0.12)
#     drug_types = random.choice(["Cannabis", "MDMA", "Cocaine", "Prescription misuse", "Psychedelics"]) if uses_recreational_drugs else "None"

#     # Medical conditions: age and BMI driven
#     condition_pool = list(COMMON_CONDITIONS)
#     conditions = []
#     if age > 45: conditions.append(random.choice(["Hypertension", "High cholesterol", "Arthritis", "None"]))
#     if bmi > 30: conditions.append(random.choice(["Diabetes Type 2", "Hypertension", "Sleep apnea", "None"]))
#     if neuroticism > 0.65: conditions.append(random.choice(["Depression", "Anxiety disorder", "None"]))
#     conditions = list(set(c for c in conditions if c != "None")) or ["None"]

#     # Therapy/mental health support
#     sees_therapist = random.random() < (0.1 + neuroticism * 0.25 + (0.1 if financial_class not in ["Very Poor", "Lower Middle Class"] else -0.05))

#     # Steps per day proxy
#     steps_per_day = int(ex_days * random.randint(1500, 4000) + random.randint(1000, 4000))

#     # Screen time (hours/day) — correlated with tech savviness and age
#     screen_base = max(1, 7 - age / 30 + personality["tech_savviness"] * 3)
#     daily_screen_time_hr = round(min(16, max(0.5, random.gauss(screen_base, 1.5))), 1)

#     return {
#         "overall_health_score": overall_health,
#         "mental_health_score": mental_health,
#         "exercise_days_per_week": ex_days,
#         "exercise_type": exercise_type,
#         "diet_type": diet,
#         "sleep_hours_per_night": sleep_hours,
#         "sleep_quality": sleep_quality,
#         "smokes": smokes,
#         "smoking_frequency": smoke_freq,
#         "drinks_alcohol": drinks_alcohol,
#         "alcohol_frequency": alcohol_freq,
#         "uses_recreational_drugs": uses_recreational_drugs,
#         "drug_types": drug_types,
#         "medical_conditions": "; ".join(conditions),
#         "sees_therapist": sees_therapist,
#         "steps_per_day": steps_per_day,
#         "daily_screen_time_hr": daily_screen_time_hr,
#         "water_intake_liters": round(random.gauss(2.0, 0.5), 1),
#         "takes_supplements": random.choices(["Yes", "No", "Sometimes"], weights=[30, 50, 20])[0],
#         "has_gym_membership": ex_days >= 3 and random.random() > 0.3,
#         "last_medical_checkup": random.choice(["Within 6 months", "6–12 months ago", "1–2 years ago", "2+ years ago", "Never"]),
#     }

# # pregancy

# HEALTH & LIFESTYLE DOMAIN — DEEP VERSION

import random

DIET_TYPES = ["Omnivore", "Vegetarian", "Vegan", "Pescatarian", "Keto", "Paleo",
              "Gluten-free", "Intermittent fasting", "Halal", "Kosher",
              "No specific diet", "Flexitarian", "Raw food", "Carnivore diet"]

EXERCISE_TYPES = ["Gym / Weight training", "Running", "Yoga", "Swimming", "Cycling",
                  "CrossFit", "Team sports", "Martial arts", "Walking only",
                  "No exercise", "Home workouts", "Dance", "Hiking", "Pilates",
                  "HIIT", "Calisthenics", "Rock climbing", "Rowing"]

SLEEP_AIDS = ["None", "Melatonin", "Prescription sleep meds", "White noise machine",
              "Herbal tea", "CBD", "Eye mask / blackout curtains", "Sleep tracking app"]

MENTAL_HEALTH_DIAGNOSES = [
    "None", "Depression", "Generalized anxiety disorder", "Social anxiety",
    "Panic disorder", "OCD", "PTSD", "ADHD", "Bipolar disorder",
    "Borderline personality disorder", "Eating disorder", "Phobia(s)",
]

VISION_STATUS = ["20/20 (no correction)", "Nearsighted (glasses/contacts)",
                 "Farsighted", "Astigmatism", "Legally blind", "Wears reading glasses only"]

DENTAL_STATUS = ["Excellent – no issues", "Good – minor tartar", "Fair – some fillings",
                 "Poor – multiple cavities", "Orthodontic treatment",
                 "Has dental implants", "Missing teeth"]

SKIN_TYPE = ["Normal", "Oily", "Dry", "Combination", "Sensitive", "Acne-prone"]

BLOOD_PRESSURE_STATUS = ["Normal (< 120/80)", "Elevated (120–129)",
                          "Stage 1 hypertension", "Stage 2 hypertension",
                          "Hypotension (low BP)", "Unknown / not checked"]

CHRONIC_PAIN_AREAS = ["None", "Lower back", "Neck/shoulders", "Knees",
                       "Headaches/migraines", "Joints (multiple)",
                       "Hands/wrists", "Feet", "Generalized fibromyalgia"]

MEDICATIONS = ["None", "Blood pressure meds", "Antidepressants", "Anxiety meds",
               "Thyroid medication", "Diabetes medication", "Chronic pain killers",
               "Birth control", "Statins (cholesterol)", "Vitamins/supplements only",
               "Allergy medication", "Inhalers (asthma)", "Multiple prescriptions"]

HEALTHCARE_ACCESS = ["Full private insurance", "Public/national health scheme",
                     "Employer-provided insurance", "Partial coverage",
                     "No insurance", "Medicaid/welfare scheme"]

COMMON_CONDITIONS = [
    "Hypertension", "Diabetes Type 2", "Asthma", "Depression", "Anxiety disorder",
    "Arthritis", "Obesity", "High cholesterol", "GERD / Acid reflux",
    "Thyroid disorder", "PCOS", "Chronic back pain", "Migraine", "ADHD",
    "Sleep apnea", "IBS", "Eczema / Psoriasis", "Diabetes Type 1",
    "Celiac disease", "Bipolar disorder", "PTSD", "Fibromyalgia", "None",
]


def generate_health(age: int, bmi: float, financial_class: str,
                    personality: dict, gender: str) -> dict:
    neuroticism       = personality["personality_neuroticism"]
    conscientiousness = personality["personality_conscientiousness"]
    self_discipline   = personality["self_discipline"]
    stress_resilience = personality["stress_resilience"]
    impulsiveness     = personality["impulsiveness"]
    openness          = personality["personality_openness"]

    # ── Overall health score ────────────────────────────────────────────────
    health_base = (
        9.0 - (age / 100) * 3.0
        - max(0, (bmi - 25) / 20)
        + conscientiousness * 1.5
        - neuroticism * 0.8
        + {"Very Poor": -1.5, "Lower Middle Class": -0.8, "Middle Class": 0,
           "Upper Middle Class": 0.5, "Upper Class": 1.0, "Rich": 1.2,
           "Extremely Rich": 1.5, "Generational Wealth": 1.3}.get(financial_class, 0)
    )
    overall_health = round(min(10, max(1, random.gauss(health_base, 0.8))), 1)

    # ── Mental health ───────────────────────────────────────────────────────
    mental_base = (
        8.0 - neuroticism * 3.0 + stress_resilience * 2.0
        - (age > 50) * 0.5
        + {"Very Poor": -2, "Lower Middle Class": -1, "Middle Class": 0,
           "Upper Middle Class": 0.5, "Upper Class": 0.8}.get(financial_class, 0)
    )
    mental_health = round(min(10, max(1, random.gauss(mental_base, 1.0))), 1)

    mental_diagnosis = random.choices(
        MENTAL_HEALTH_DIAGNOSES,
        weights=[50, 10, 8, 5, 3, 3, 4, 5, 2, 2, 3, 5]
    )[0]
    if neuroticism > 0.7 and mental_diagnosis == "None":
        mental_diagnosis = random.choice(["Depression", "Generalized anxiety disorder", "Social anxiety"])

    # ── Exercise ────────────────────────────────────────────────────────────
    if self_discipline > 0.7:
        ex_days = random.choices([0,1,2,3,4,5,6,7], weights=[3,5,10,20,25,22,10,5])[0]
    elif self_discipline > 0.4:
        ex_days = random.choices([0,1,2,3,4,5,6,7], weights=[12,15,20,22,15,10,4,2])[0]
    else:
        ex_days = random.choices([0,1,2,3,4,5,6,7], weights=[35,25,18,10,6,4,1,1])[0]

    exercise_type     = random.choice(EXERCISE_TYPES) if ex_days > 0 else "No exercise"
    exercise_duration = random.choices([15, 20, 30, 45, 60, 90, 120],
                                        weights=[5,8,25,30,20,8,4])[0] if ex_days > 0 else 0
    exercise_intensity = random.choice(["Low (walking pace)", "Moderate", "High", "Very high / Elite"]) if ex_days > 0 else "N/A"
    has_personal_trainer = (ex_days >= 3 and
                             random.random() < {"Very Poor": 0.01, "Lower Middle Class": 0.03,
                                                "Middle Class": 0.08, "Upper Middle Class": 0.20,
                                                "Upper Class": 0.40, "Rich": 0.65,
                                                "Extremely Rich": 0.85, "Generational Wealth": 0.80}.get(financial_class, 0.1))
    gym_monthly_cost = (round(random.uniform(10, 300) *
                              {"Very Poor": 0.3, "Lower Middle Class": 0.6, "Middle Class": 1.0,
                               "Upper Middle Class": 1.5, "Upper Class": 2.5, "Rich": 4.0,
                               "Extremely Rich": 8.0, "Generational Wealth": 10.0}.get(financial_class, 1.0), 2)
                        if ex_days > 0 else 0)
    monthly_fitness_app_spend = round(random.uniform(0, 30), 2) if random.random() < 0.3 else 0

    # ── Diet detail ─────────────────────────────────────────────────────────
    if financial_class in ["Very Poor", "Lower Middle Class"]:
        diet = random.choices(DIET_TYPES, weights=[50,10,2,4,2,1,3,3,5,2,16,1,0,1])[0]
    elif financial_class in ["Upper Class","Rich","Extremely Rich","Generational Wealth"]:
        diet = random.choices(DIET_TYPES, weights=[18,12,10,8,8,5,5,8,5,5,6,6,2,2])[0]
    else:
        diet = random.choices(DIET_TYPES, weights=[35,12,4,6,5,3,4,5,6,3,13,3,0,1])[0]

    calories_per_day     = random.choices([1200,1500,1800,2000,2200,2500,3000,3500],
                                           weights=[5,10,20,25,20,12,5,3])[0]
    meal_prep_habit      = random.choices(["Never","Occasionally","Weekly meal prep","Daily cook"],
                                           weights=[30,30,25,15])[0]
    eats_breakfast       = random.random() > 0.25
    fruit_veg_servings   = random.choices([0,1,2,3,4,5,6,7,8], weights=[5,10,20,25,20,10,5,3,2])[0]
    processed_food_index = round(max(0, min(10,
        random.gauss({"Very Poor":7,"Lower Middle Class":6,"Middle Class":5,
                      "Upper Middle Class":3,"Upper Class":2,"Rich":1.5,
                      "Extremely Rich":1,"Generational Wealth":1}.get(financial_class,5), 1.5))), 1)
    junk_food_days_per_week = random.choices([0,1,2,3,4,5,6,7],
                                              weights=[10,15,20,20,15,10,7,3])[0]

    # ── Sleep ───────────────────────────────────────────────────────────────
    if age < 18:    sleep_hours = round(random.gauss(9.0, 0.8), 1)
    elif age < 65:  sleep_hours = round(random.gauss(7.0, 1.2), 1)
    else:           sleep_hours = round(random.gauss(7.5, 1.3), 1)
    sleep_hours = round(min(12, max(3, sleep_hours)), 1)

    sleep_quality = random.choices(
        ["Excellent","Good","Average","Poor","Very Poor","Insomnia"],
        weights=[max(1,stress_resilience*25), 20, 20,
                 max(1,neuroticism*20), max(1,neuroticism*10), max(1,neuroticism*5)]
    )[0]
    sleep_schedule = random.choice(["Regular (same time daily)","Irregular","Night owl (sleeps late)",
                                     "Early riser","Shift-based"])
    sleep_aid = random.choices(SLEEP_AIDS, weights=[55,12,5,8,8,3,5,4])[0]
    naps_per_week = random.choices([0,1,2,3,5,7], weights=[40,20,15,12,8,5])[0]

    # ── Addictions / substances ─────────────────────────────────────────────
    smokes = random.random() < (0.10 + impulsiveness * 0.25 - conscientiousness * 0.10)
    smoke_type = random.choice(["Cigarettes","Vaping/e-cigarette","Cigars","Hookah","Multiple"]) if smokes else "None"
    cigarettes_per_day = random.choices([1,5,10,15,20,30],
                                         weights=[15,20,30,20,10,5])[0] if smokes else 0
    years_smoking = max(0, age - random.randint(15,22)) if smokes else 0
    smoke_freq = random.choice(["Daily","Occasionally","Rarely"]) if smokes else "Never"

    drinks_alcohol = random.random() < (0.30 + impulsiveness*0.20 + personality["adventure_seeking"]*0.10)
    alcohol_freq   = random.choice(["Daily","Several times/week","Weekly","Monthly","Rarely"]) if drinks_alcohol else "Never"
    drinks_per_sitting = random.choices([1,2,3,4,5,6,8,10],
                                         weights=[15,20,25,20,10,5,3,2])[0] if drinks_alcohol else 0
    alcohol_type_pref  = random.choice(["Beer","Wine","Spirits/cocktails","Mixed","No preference"]) if drinks_alcohol else "None"

    uses_recreational_drugs = random.random() < (0.05 + impulsiveness*0.12)
    drug_types = random.choice(["Cannabis","MDMA","Cocaine","Prescription misuse","Psychedelics","Multiple"]) if uses_recreational_drugs else "None"
    drug_frequency = random.choice(["Daily","Weekly","Monthly","Rarely/once"]) if uses_recreational_drugs else "None"

    caffeine_cups_per_day = random.choices([0,1,2,3,4,5,6,8],
                                            weights=[8,20,30,22,12,5,2,1])[0]

    # ── Medical conditions ──────────────────────────────────────────────────
    conditions = []
    if age > 45:  conditions.append(random.choice(["Hypertension","High cholesterol","Arthritis","None"]))
    if bmi > 30:  conditions.append(random.choice(["Diabetes Type 2","Hypertension","Sleep apnea","None"]))
    if neuroticism > 0.65: conditions.append(random.choice(["Depression","Anxiety disorder","None"]))
    conditions = list(set(c for c in conditions if c != "None")) or ["None"]

    hospitalizations_lifetime = random.choices([0,1,2,3,4,5],
                                                weights=[45,25,15,8,4,3])[0]
    surgeries_lifetime = random.choices([0,1,2,3], weights=[60,25,10,5])[0]
    surgery_types = random.choice(["Appendectomy","Knee surgery","C-section","Heart surgery",
                                    "Cosmetic surgery","Dental surgery","Tonsillectomy","None"]) if surgeries_lifetime > 0 else "None"

    # ── Blood pressure / vitals ─────────────────────────────────────────────
    if age < 30:
        bp_status = random.choices(["Normal (< 120/80)","Elevated (120–129)","Stage 1 hypertension","Hypotension (low BP)","Unknown / not checked"],
                                    weights=[60,15,5,8,12])[0]
    elif age < 50:
        bp_status = random.choices(["Normal (< 120/80)","Elevated (120–129)","Stage 1 hypertension","Stage 2 hypertension","Unknown / not checked"],
                                    weights=[45,20,18,7,10])[0]
    else:
        bp_status = random.choices(["Normal (< 120/80)","Elevated (120–129)","Stage 1 hypertension","Stage 2 hypertension","Unknown / not checked"],
                                    weights=[30,20,25,15,10])[0]

    resting_heart_rate = random.choices([45,55,65,72,80,90,100],
                                         weights=[3,10,25,30,20,8,4])[0]

    # ── Medications ─────────────────────────────────────────────────────────
    medication = random.choices(MEDICATIONS, weights=[40,8,8,5,5,5,4,5,5,8,3,2,2])[0]
    monthly_medication_spend = round(random.uniform(10,500) *
                                      {"Very Poor":0.3,"Lower Middle Class":0.6,"Middle Class":1.0,
                                       "Upper Middle Class":1.5,"Upper Class":2.5,"Rich":4.0,
                                       "Extremely Rich":6.0,"Generational Wealth":6.0}.get(financial_class,1.0), 2) \
                                if medication != "None" else 0

    # ── Vision / Dental ─────────────────────────────────────────────────────
    vision_status  = random.choices(VISION_STATUS, weights=[35,30,10,15,1,9])[0]
    if age > 45: vision_status = random.choices(VISION_STATUS, weights=[15,35,15,20,2,13])[0]
    dental_status  = random.choices(["Excellent – no issues","Good – minor tartar","Fair – some fillings",
                                      "Poor – multiple cavities","Orthodontic treatment",
                                      "Has dental implants","Missing teeth"],
                                     weights=[25,30,22,10,5,5,3])[0]
    dental_visits_per_year = random.choices([0,1,2,3,4],
                                             weights=[20,30,30,12,8])[0]
    monthly_dental_spend = round(random.uniform(0,150), 2)

    # ── Skin / Body ──────────────────────────────────────────────────────────
    skin_type = random.choice(["Normal","Oily","Dry","Combination","Sensitive","Acne-prone"])
    has_tattoos  = random.random() < (0.15 + personality["adventure_seeking"]*0.2 + (0.1 if age < 35 else 0))
    num_tattoos  = random.randint(1,12) if has_tattoos else 0
    has_piercings = random.random() < (0.2 + (0.15 if gender in ["Female","Transgender Female"] else 0))

    # ── Chronic pain ─────────────────────────────────────────────────────────
    has_chronic_pain = random.random() < (0.05 + (age/300) + neuroticism*0.15 + (bmi-25)*0.005)
    chronic_pain_area = random.choice(["None","Lower back","Neck/shoulders","Knees",
                                        "Headaches/migraines","Joints (multiple)",
                                        "Hands/wrists","Feet"]) if has_chronic_pain else "None"
    pain_severity = round(random.uniform(3,10), 1) if has_chronic_pain else 0

    # ── Reproductive / Gender-specific ──────────────────────────────────────
    if gender in ["Female","Transgender Female"] and 12 <= age <= 55:
        uses_contraception = random.random() < 0.55
        contraception_type = random.choice(["Oral contraceptive pill","IUD","Condom",
                                             "Implant","Injection","Natural methods","None"]) if uses_contraception else "None"
        has_menstrual_irregularity = random.random() < 0.25
    else:
        uses_contraception = False
        contraception_type = "N/A"
        has_menstrual_irregularity = False

    # ── Healthcare access ────────────────────────────────────────────────────
    healthcare_access = random.choices(
        HEALTHCARE_ACCESS,
        weights=[
            {"Very Poor":2,"Lower Middle Class":5,"Middle Class":12,
             "Upper Middle Class":35,"Upper Class":55,"Rich":70,
             "Extremely Rich":80,"Generational Wealth":80}.get(financial_class,15),
            30, 20, 15,
            max(1,{"Very Poor":40,"Lower Middle Class":25,"Middle Class":12,
                   "Upper Middle Class":5,"Upper Class":2,"Rich":1}.get(financial_class,10)),
            max(1,{"Very Poor":20,"Lower Middle Class":10}.get(financial_class,5)),
        ]
    )[0]

    sees_therapist = random.random() < (0.08 + neuroticism*0.25 +
                                         (0.1 if financial_class not in ["Very Poor","Lower Middle Class"] else -0.05))
    therapy_frequency = random.choice(["Weekly","Bi-weekly","Monthly","As needed"]) if sees_therapist else "Never"
    monthly_therapy_cost = round(random.uniform(80,350), 2) if sees_therapist else 0

    steps_per_day = int(ex_days * random.randint(1500,4000) + random.randint(1000,4000))
    daily_screen_time_hr = round(min(16, max(0.5,
        random.gauss(max(1, 7 - age/30 + personality["tech_savviness"]*3), 1.5))), 1)

    # ── Allergies ────────────────────────────────────────────────────────────
    has_food_allergy = random.random() < 0.15
    food_allergy_type = random.choice(["Gluten","Lactose","Nuts","Shellfish","Eggs","Soy","Multiple"]) if has_food_allergy else "None"
    has_environmental_allergy = random.random() < 0.25
    env_allergy_type = random.choice(["Pollen","Dust mites","Pet dander","Mold","Insect stings","Multiple"]) if has_environmental_allergy else "None"

    # ── Injury history ───────────────────────────────────────────────────────
    has_past_injury = random.random() < (0.15 + personality["adventure_seeking"]*0.2 + age/300)
    injury_type = random.choice(["Broken bone","Torn ligament","Sports injury","Car accident injury",
                                  "Work-related injury","Head injury / concussion","Burn","None"]) if has_past_injury else "None"
    injury_year = random.randint(max(1990, 2024-age), 2024) if has_past_injury else None
    has_disability_from_injury = random.random() < 0.15 if has_past_injury else False

    total_monthly_health_spend = round(
        gym_monthly_cost + monthly_medication_spend + monthly_dental_spend +
        monthly_therapy_cost + monthly_fitness_app_spend +
        random.uniform(10,80), 2  # supplements / OTC meds
    )

    return {
        # Overall
        "overall_health_score": overall_health,
        "mental_health_score": mental_health,
        "mental_health_diagnosis": mental_diagnosis,
        "blood_pressure_status": bp_status,
        "resting_heart_rate_bpm": resting_heart_rate,

        # Exercise
        "exercise_days_per_week": ex_days,
        "exercise_type": exercise_type,
        "exercise_duration_minutes": exercise_duration,
        "exercise_intensity": exercise_intensity,
        "has_personal_trainer": has_personal_trainer,
        "has_gym_membership": ex_days >= 3 and random.random() > 0.3,
        "gym_monthly_cost_usd": gym_monthly_cost,
        "monthly_fitness_app_spend_usd": monthly_fitness_app_spend,
        "steps_per_day": steps_per_day,

        # Diet
        "diet_type": diet,
        "calories_per_day_est": calories_per_day,
        "meal_prep_habit": meal_prep_habit,
        "eats_breakfast_daily": eats_breakfast,
        "fruit_veg_servings_per_day": fruit_veg_servings,
        "processed_food_index": processed_food_index,
        "junk_food_days_per_week": junk_food_days_per_week,
        "caffeine_cups_per_day": caffeine_cups_per_day,
        "water_intake_liters": round(random.gauss(2.0, 0.5), 1),
        "takes_supplements": random.choices(["Yes","No","Sometimes"], weights=[30,50,20])[0],

        # Sleep
        "sleep_hours_per_night": sleep_hours,
        "sleep_quality": sleep_quality,
        "sleep_schedule_type": sleep_schedule,
        "sleep_aid_used": sleep_aid,
        "naps_per_week": naps_per_week,

        # Substances
        "smokes": smokes,
        "smoke_type": smoke_type,
        "cigarettes_per_day": cigarettes_per_day,
        "years_of_smoking": years_smoking,
        "smoking_frequency": smoke_freq,
        "drinks_alcohol": drinks_alcohol,
        "alcohol_frequency": alcohol_freq,
        "drinks_per_sitting": drinks_per_sitting,
        "alcohol_type_preference": alcohol_type_pref,
        "uses_recreational_drugs": uses_recreational_drugs,
        "drug_types": drug_types,
        "drug_use_frequency": drug_frequency,

        # Medical history
        "medical_conditions": "; ".join(conditions) if conditions else "None",
        "hospitalizations_lifetime": hospitalizations_lifetime,
        "surgeries_lifetime": surgeries_lifetime,
        "surgery_types": surgery_types,
        "current_medications": medication,
        "monthly_medication_spend_usd": monthly_medication_spend,

        # Vision / Dental
        "vision_status": vision_status,
        "dental_health_status": dental_status,
        "dental_visits_per_year": dental_visits_per_year,
        "monthly_dental_spend_usd": monthly_dental_spend,

        # Body
        "skin_type": skin_type,
        "has_tattoos": has_tattoos,
        "number_of_tattoos": num_tattoos,
        "has_piercings": has_piercings,

        # Pain / chronic
        "has_chronic_pain": has_chronic_pain,
        "chronic_pain_area": chronic_pain_area,
        "chronic_pain_severity": pain_severity,

        # Reproductive
        "uses_contraception": uses_contraception,
        "contraception_type": contraception_type,
        "has_menstrual_irregularity": has_menstrual_irregularity,

        # Allergies
        "has_food_allergy": has_food_allergy,
        "food_allergy_type": food_allergy_type,
        "has_environmental_allergy": has_environmental_allergy,
        "environmental_allergy_type": env_allergy_type,

        # Injury
        "has_past_injury": has_past_injury,
        "injury_type": injury_type,
        "injury_year": injury_year if injury_year else "N/A",
        "disability_from_injury": has_disability_from_injury,

        # Healthcare access
        "healthcare_access_type": healthcare_access,
        "sees_therapist": sees_therapist,
        "therapy_frequency": therapy_frequency,
        "monthly_therapy_cost_usd": monthly_therapy_cost,
        "last_medical_checkup": random.choice(["Within 6 months","6–12 months ago",
                                                "1–2 years ago","2+ years ago","Never"]),
        "total_monthly_health_spend_usd": total_monthly_health_spend,
        "daily_screen_time_hr": daily_screen_time_hr,
    }