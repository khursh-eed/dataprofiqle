"""
TRAVEL — DEEP DOMAIN
Detailed trip history, booking habits, accommodation preferences,
flight class, travel insurance, bucket list, visa status, travel anxiety.
"""
import random

ACCOMMODATION_TYPES = ["Luxury hotel (5-star)","Business hotel (3-4 star)","Budget hotel / Motel",
                        "Airbnb / Vacation rental","Hostel","Resort","Boutique hotel",
                        "Camping / Glamping","House of friends/family","Serviced apartment"]
FLIGHT_CLASSES = ["Economy","Premium Economy","Business class","First class","Private jet"]
BOOKING_PLATFORMS = ["Booking.com","Airbnb","Expedia","Google Flights","Skyscanner",
                      "MakeMyTrip","Agoda","Direct with airline/hotel","Travel agent"]
TRAVEL_COMPANIONS = ["Solo","With partner","With family (children)","With friends",
                      "With parents","Work/business travel","Organised group tour"]
TRAVEL_MOTIVATIONS = ["Relaxation / beach","Adventure / nature","Cultural exploration",
                       "Food tourism","Luxury experience","Digital nomad / work",
                       "Religious / pilgrimage","Medical tourism","Visiting family"]
VISA_PASSPORT_TYPES = ["Strong passport (60+ visa-free)","Mid-tier (30–60 visa-free)",
                        "Weak passport (< 30 visa-free)","Stateless / refugee travel document"]

def generate_travel_deep(age: int, financial_class: str, personality: dict,
                          relationship: str, children: int, has_passport: bool) -> dict:
    openness = personality["personality_openness"]
    adventure = personality["adventure_seeking"]
    risk_tol = personality["risk_tolerance"]
    conscientiousness = personality["personality_conscientiousness"]

    # ── Trip frequency & history ──────────────────────────────────────────────
    trips_per_year = {
        "Very Poor":random.choices([0,1], weights=[80,20])[0],
        "Lower Middle Class":random.choices([0,1,2], weights=[50,35,15])[0],
        "Middle Class":random.choices([0,1,2,3], weights=[25,35,28,12])[0],
        "Upper Middle Class":random.choices([1,2,3,4,5], weights=[15,25,30,20,10])[0],
        "Upper Class":random.choices([2,3,4,5,6,8], weights=[10,15,25,25,15,10])[0],
        "Rich":random.choices([3,4,6,8,12,24], weights=[5,10,20,30,25,10])[0],
        "Extremely Rich":random.choices([6,10,15,20,30,52], weights=[5,10,15,25,30,15])[0],
        "Generational Wealth":random.choices([10,20,30,52], weights=[15,25,35,25])[0],
    }.get(financial_class, 1)

    countries_visited_lifetime = max(0, int(random.gauss(
        trips_per_year * max(1, age - 18) * 0.3 + 1, 5
    )))
    continents_visited = min(7, max(1, countries_visited_lifetime // 5 + 1))
    longest_trip_days = random.choices([2,3,5,7,10,14,21,30,60,90,180,365],
                                        weights=[5,8,12,18,18,15,10,7,3,2,1,1])[0]

    # ── Upcoming trip ──────────────────────────────────────────────────────────
    has_trip_planned = random.random() < (0.3 + (trips_per_year / 20))
    months_until_next_trip = random.randint(1,12) if has_trip_planned else 0
    next_trip_destination_type = random.choice(["Beach","Mountain","City break","Safari",
                                                  "Heritage/cultural","Cruise","Road trip"]) if has_trip_planned else "None"
    planned_trip_budget_usd = round(random.uniform(200, 50000) *
                                     {"Very Poor":0.1,"Lower Middle Class":0.3,"Middle Class":0.8,
                                      "Upper Middle Class":1.8,"Upper Class":4,"Rich":10,
                                      "Extremely Rich":30,"Generational Wealth":60}.get(financial_class,1.0), 2) if has_trip_planned else 0

    # ── Flight preferences ────────────────────────────────────────────────────
    flight_class = random.choices(
        FLIGHT_CLASSES,
        weights=[
            max(1, {"Very Poor":70,"Lower Middle Class":60,"Middle Class":50,"Upper Middle Class":35,
                    "Upper Class":20,"Rich":10,"Extremely Rich":3,"Generational Wealth":1}.get(financial_class,50)),
            15,
            max(1, {"Upper Middle Class":15,"Upper Class":35,"Rich":45,"Extremely Rich":25,"Generational Wealth":15}.get(financial_class,8)),
            max(1, {"Upper Class":15,"Rich":30,"Extremely Rich":35,"Generational Wealth":30}.get(financial_class,3)),
            max(1, {"Extremely Rich":20,"Generational Wealth":40}.get(financial_class,0)),
        ]
    )[0]

    has_airline_loyalty_card = random.random() < (0.1 + trips_per_year * 0.08)
    airline_loyalty_tier = random.choices(["No card","Silver","Gold","Platinum","Lifetime elite"],
                                           weights=[50,20,15,10,5])[0] if has_airline_loyalty_card else "No card"
    books_in_advance_days = random.choices([1,7,14,30,60,90,180],
                                            weights=[5,10,15,25,25,15,5])[0]

    # ── Accommodation ──────────────────────────────────────────────────────────
    acc_weights = {
        "Very Poor":          [0,0,10,5,30,0,3,10,40,2],
        "Lower Middle Class": [0,5,30,15,20,0,5,5,15,5],
        "Middle Class":       [2,20,25,25,5,3,8,5,5,2],
        "Upper Middle Class": [5,35,10,30,2,5,8,2,1,2],
        "Upper Class":        [20,30,3,20,0,15,10,0,0,2],
        "Rich":               [45,20,0,15,0,15,5,0,0,0],
        "Extremely Rich":     [60,15,0,10,0,15,0,0,0,0],
        "Generational Wealth":[70,10,0,8,0,12,0,0,0,0],
    }
    acc_w = acc_weights.get(financial_class, acc_weights["Middle Class"])
    accommodation_preference = random.choices(ACCOMMODATION_TYPES, weights=acc_w)[0]

    avg_nightly_hotel_rate_usd = round(random.uniform(20, 5000) *
                                        {"Very Poor":0.1,"Lower Middle Class":0.3,"Middle Class":0.8,
                                         "Upper Middle Class":1.5,"Upper Class":4,"Rich":12,
                                         "Extremely Rich":35,"Generational Wealth":80}.get(financial_class,1.0), 2)

    # ── Booking habits ────────────────────────────────────────────────────────
    booking_platform = random.choice(BOOKING_PLATFORMS)
    compares_prices = random.random() < (conscientiousness*0.5 + 0.3)
    books_travel_insurance = random.random() < (0.2 + conscientiousness*0.4 +
                                                  (0.2 if financial_class not in ["Very Poor","Lower Middle Class"] else 0))
    avg_travel_insurance_cost = round(random.uniform(20, 300), 2) if books_travel_insurance else 0

    # ── Travel companions ──────────────────────────────────────────────────────
    travel_companion = random.choices(
        TRAVEL_COMPANIONS,
        weights=[
            adventure*20 + openness*10,
            15 if relationship in ["Married","In a relationship","Cohabiting / Living together"] else 5,
            20 if children > 0 else 5,
            20,10,10,5
        ]
    )[0]

    # ── Motivation ────────────────────────────────────────────────────────────
    travel_motivation = random.choice(TRAVEL_MOTIVATIONS)

    # ── Spend & budget ────────────────────────────────────────────────────────
    annual_travel_spend = round(trips_per_year * longest_trip_days * avg_nightly_hotel_rate_usd * 0.5 +
                                 trips_per_year * random.uniform(200, 2000), 2)

    # ── Passport & visa ───────────────────────────────────────────────────────
    passport_strength = random.choices(VISA_PASSPORT_TYPES, weights=[45,30,20,5])[0]
    has_multiple_passports = random.random() < (0.03 + (0.2 if financial_class in ["Rich","Extremely Rich","Generational Wealth"] else 0))
    visa_rejections_lifetime = random.choices([0,1,2,3], weights=[75,15,7,3])[0]

    # ── Attitudes ─────────────────────────────────────────────────────────────
    travel_anxiety_score = round(min(10, max(1, random.gauss(
        personality["personality_neuroticism"]*6 + 2, 1.5
    ))), 1)
    overpacks_luggage = random.choices(["Always","Usually","Sometimes","Rarely","Never"],
                                        weights=[10,20,30,25,15])[0]
    has_bucket_list = random.random() < (openness*0.7)
    bucket_list_destinations = random.choices([0,3,5,10,20,50,100],
                                               weights=[10,15,20,25,18,8,4])[0] if has_bucket_list else 0

    return {
        # History
        "trips_per_year": trips_per_year,
        "countries_visited_lifetime": countries_visited_lifetime,
        "continents_visited": continents_visited,
        "longest_trip_days": longest_trip_days,
        "has_passport": has_passport,
        "passport_strength": passport_strength,
        "has_multiple_passports": has_multiple_passports,
        "visa_rejections_lifetime": visa_rejections_lifetime,

        # Upcoming
        "has_trip_currently_planned": has_trip_planned,
        "months_until_next_trip": months_until_next_trip,
        "next_trip_type": next_trip_destination_type,
        "planned_trip_budget_usd": planned_trip_budget_usd,

        # Preferences
        "flight_class_preference": flight_class,
        "has_airline_loyalty_card": has_airline_loyalty_card,
        "airline_loyalty_tier": airline_loyalty_tier,
        "books_flights_advance_days": books_in_advance_days,
        "accommodation_preference": accommodation_preference,
        "avg_nightly_hotel_rate_usd": avg_nightly_hotel_rate_usd,
        "preferred_booking_platform": booking_platform,
        "compares_travel_prices": compares_prices,
        "buys_travel_insurance": books_travel_insurance,
        "avg_travel_insurance_cost_usd": avg_travel_insurance_cost,

        # Companions & motivation
        "travel_companion_type": travel_companion,
        "primary_travel_motivation": travel_motivation,

        # Spend
        "annual_travel_spend_usd": annual_travel_spend,

        # Attitudes
        "travel_anxiety_score": travel_anxiety_score,
        "overpacks_luggage": overpacks_luggage,
        "has_travel_bucket_list": has_bucket_list,
        "bucket_list_destination_count": bucket_list_destinations,
        "prefers_planned_vs_spontaneous": random.choices(["Fully planned","Loosely planned",
                                                            "Spontaneous","Fully spontaneous"],
                                                          weights=[25,35,25,15])[0],
    }