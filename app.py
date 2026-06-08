"""
Streamlit UI — Synthetic Profile Generator v2
Run: streamlit run app_v2.py
"""
import streamlit as st
import pandas as pd
import random, sys, os

st.set_page_config(page_title="Synthetic Profile Generator", layout="wide")
st.title("🧬 Synthetic Human Profile Generator")
st.caption("Generate realistic synthetic human behaviour data — 800+ columns across 22 domains.")

DOMAIN_MAP = {
    "🪪 Identity & Demographics":   ["profile_id","full_name","age","gender","ethnicity","sexual_orientation","nationality","city","country","relationship_status","number_of_children","number_of_siblings","birth_order","living_situation","primary_language","languages_spoken","religion","political_leaning","height_cm","weight_kg","bmi","body_type","blood_type","has_disability","is_immigrant","generation"],
    "🧠 Personality":               ["personality_","impulsiveness","risk_tolerance","empathy_score","ambition_score","creativity_score","tech_savviness","social_influence_score","stubbornness","patience_score","optimism_score","self_discipline","curiosity_score","competitiveness","envy_tendency","generosity_score","stress_resilience","adventure_seeking","introvert_extrovert","decision_style","conflict_style"],
    "💰 Financial & Employment":    ["financial_class","annual_income","monthly_income","monthly_savings","monthly_expenses","savings_rate","has_debt","total_debt","debt_types","credit_score","invests","investment_types","owns_home","has_car","car_type","financial_stress","impulse_buyer","uses_budget_app","has_insurance","financial_literacy","employment_status","profession","industry","years_of_experience","job_satisfaction","has_side_hustle","side_hustle_type","remote_work","managerial_role","education_level"],
    "🏥 Health & Lifestyle":        ["overall_health","mental_health","blood_pressure","resting_heart","exercise_","diet_","sleep_","smokes","smoke_","cigarettes","years_of_smoking","drinks_alcohol","alcohol_","uses_recreational","drug_","medical_conditions","hospitalizations","surgeries","surgery_","current_medications","monthly_medication","vision_","dental_","skin_type","has_tattoos","number_of_tattoos","has_piercings","has_chronic_pain","chronic_pain","uses_contraception","contraception_","has_menstrual","has_food_allergy","food_allergy","has_environmental_allergy","environmental_allergy","has_past_injury","injury_","disability_from","healthcare_access","sees_therapist","therapy_","last_medical","total_monthly_health","daily_screen_time","calories_per_day","meal_prep","eats_breakfast","fruit_veg","processed_food","junk_food","caffeine","water_intake","takes_supplements","steps_per_day","naps_per_week"],
    "🍕 Food & Dining":             ["cooking_skill","cooks_from_scratch","favourite_cuisine_to_cook","uses_recipe_app","recipe_app","kitchen_tools","meals_per_day","skips_meals","meal_skipped","eats_after_10pm","dine_out","favourite_restaurant","avg_restaurant","tipping","uses_food_delivery","food_delivery","favourite_delivery","avg_delivery","monthly_food_delivery","uses_meal_kit","meal_kit","grocery_","monthly_grocery","shops_at_organic","snacks_per_day","favourite_snack","late_night_snacking","food_photography","posts_food","follows_food","has_food_intol","calorie_aware","total_monthly_food"],
    "✈️ Travel":                    ["trips_per_year","countries_visited","continents_visited","longest_trip","has_passport","passport_strength","has_multiple_passports","visa_rejections","has_trip_currently","months_until_next","next_trip","planned_trip","flight_class","has_airline_loyalty","airline_loyalty","books_flights","accommodation_preference","avg_nightly_hotel","preferred_booking","compares_travel","buys_travel_insurance","avg_travel_insurance","travel_companion","primary_travel_motiv","annual_travel_spend","travel_anxiety","overpacks","has_travel_bucket","bucket_list_destination","prefers_planned"],
    "🛍️ Shopping":                  ["monthly_shopping_spend","impulse_buy","discount_sensitivity","preferred_brand_tier","shopping_channel","preferred_payment","favorite_product_categories","influenced_by_social_media","social_shopping","has_active_subscriptions","subscription_services","product_return","uses_loyalty","shops_sustainably","average_basket","preferred_shopping_day","uses_comparison","buys_secondhand"],
    "📱 Media & Content":           ["social_platforms","primary_social_platform","daily_social_media","social_content","is_content_creator","creator_platform","follower_count","posts_per_week","ott_services","daily_streaming","favorite_genres","is_gamer","gaming_type","gaming_hours","music_platform","favorite_music_genres","news_source","follows_news","reads_books","reading_type","books_per_year","listens_to_podcasts","podcast_category","attends_live_events","binge_watching"],
    "👥 Social & Communication":    ["social_circle","social_activity","loneliness","has_mentor","is_mentor","makes_new_friends","keeps_in_touch_with_family","social_anxiety","conflict_resolution","prefers_online","primary_communication","communication_style","email_response","uses_emojis","video_call_comfort","avg_daily_messages","ghosting_tendency"],
    "💼 Career (Deep)":             ["jobs_held","avg_job_tenure","is_job_hopper","was_ever_fired","was_ever_laid_off","salary_avg_annual","received_promotion","number_of_promotions","has_negotiated","salary_negotiation","work_environment","direct_reports","management_style_used","relationship_with_boss","top_professional_skills","burnout","work_life_balance","overtime_hours","takes_all_vacation","career_challenge","is_freelance","freelance_","has_retirement_plan","retirement_plan","monthly_retirement","expected_retirement","attends_conferences","reads_industry","actively_job_searching","dream_job","willing_to_relocate"],
    "🏦 Finance (Deep)":            ["primary_bank","has_checking","has_savings","has_brokerage","has_offshore","number_of_credit_cards","credit_card_utilization","months_of_emergency","monthly_spend_food","monthly_spend_housing","monthly_spend_transport","monthly_spend_entertainment","monthly_spend_clothing","monthly_spend_healthcare","monthly_spend_education","monthly_spend_misc","owns_crypto","crypto_","real_estate_types","number_of_properties","total_property_value","monthly_rental_income","has_life_insurance","life_insurance","has_health_insurance","has_home_insurance","has_disability_ins","tax_filing","effective_tax_rate","annual_tax_paid","has_experienced_financial","scarcity_mindset","estimated_net_worth","interested_in_fire","has_written_will"],
    "🐾 Pets":                      ["has_pet","number_of_pets","pet_types","primary_pet","pet_acquisition","pet_monthly","pet_has_insurance","pet_insurance","pet_total","pet_training","pet_personality","pet_vaccinated","pet_indoor","owner_considers_pet","owner_has_lost","would_spend_on_emergency_vet","pet_social_media","reason_no_pet"],
    "🏠 Home Environment":          ["home_"],
    "🕌 Spirituality & Beliefs":    ["place_of_worship","worship_visit","prayer_frequency","religious_text","fasting_practice","pilgrimage","religion_parental","religion_media","personal_religious","religious_conservatism","interfaith","religious_intolerance","superstition","community_belonging_via","has_experienced_faith","doubt_","considered_religious","has_converted","was_raised_religious","still_follows_faith","believes_in_astrology","astrology_influence","religion_guides","existential_orientation","moral_framework","attitude_toward_religious","religious_identity","talks_about_religion"],
    "🚗 Vehicle & Transport":       ["owns_vehicle","number_of_vehicles","primary_vehicle","vehicle_fuel","vehicle_transmission","vehicle_color","vehicle_mileage","vehicle_has_loan","vehicle_loan","vehicle_insurance","vehicle_monthly","driver_years","driving_style","accidents_lifetime","traffic_violations","has_drivers_license","uses_rideshare","monthly_rideshare","uses_public_transport","monthly_public_transport","has_bicycle","has_electric_scooter","prefers_eco_transport","avg_annual_km"],
    "👗 Wardrobe & Fashion":        ["fashion_style","monthly_clothing","favorite_clothing_brand","buys_luxury_fashion","buys_secondhand_clothing","follows_fashion_trends","wardrobe_size","shoe_brand","number_of_shoe_pairs","monthly_shoe","has_watch","watch_brand","watch_estimated","monthly_jewellery","owns_luxury_handbag","grooming_frequency","haircut_frequency","avg_haircut","hair_treatment","uses_skincare","skincare_routine","monthly_skincare","uses_makeup","monthly_makeup","has_signature_fragrance","fragrance_brand","total_monthly_appearance","dresses_to_impress","clothes_shopping_trigger"],
    "💑 Relationships":             ["past_relationships","longest_relationship","main_breakup","initiated_breakups","has_cheated","been_cheated","uses_dating_apps","dating_apps_used","dates_per_month","attachment_style","love_language","conflict_resolution_style","jealousy_score","trust_in_partner","relationship_satisfaction","arguments_per_month","considers_ending","partner_employment","number_of_close_friends","number_of_acquaintances","has_best_friend","years_knowing","keeps_in_touch_with_exes","loneliness_score","has_strong_support","emotional_support_sources","relationship_with_mother","relationship_with_father","calls_parents","grew_up_with","family_history_of","attends_networking","linkedin_active","professional_network","mentors_others"],
    "🎵 Music Behavior":            ["music_while_working","music_while_sleeping","lyric_vs_beat","mood_based_listening","playlist_organisation","music_discovery","nostalgic_music","concert_attendance","concerts_attended","daily_music","monthly_music_spend","is_audiophile","owns_vinyl","uses_hi_fi","syncs_music","skips_songs","repeat_one_song","genre_pref_","devotional_music","sad_music_preference","aggressive_music_preference"],
    "🧩 Cognitive & Learning":      ["learning_style_","dominant_learning","attention_span","deep_work_ability","multitasking_preference","curiosity_index","experimentation_tendency","adaptability_to_change","analytical_thinking","creativity_tendency","thinking_style","memory_retention","memory_strength","learning_speed","routine_preference","prefers_structured","prefers_self_directed","prefers_collaborative","thrives_under_deadline","note_taking_style","problem_solving_style","information_processing_style"],
    "👶 Childhood & Upbringing":    ["childhood_","financially_unstable_childhood","luxury_exposure","normalised_high_spending","strict_parenting","emotional_support_received","parents_fought","family_decision_making","reward_punishment","sibling_comparison","academic_pressure","high_achiever_origin","upbringing_location","family_mobility","family_moves","first_major_responsibility","independence_level","trauma_exposure","trauma_type","risk_aversion_from","savings_obsession","validation_seeking","people_pleaser","distrust_authority","emotional_neglect_in"],
    "🌐 Internet & Algorithmic":    ["doomscrolling","reels_short_form","preferred_content_length","notification_check","multi_device","attention_fragmentation","streaming_binge_tendency","incognito_browsing","tab_hoarding","search_engine_dependence","review_reading_depth","meme_sharing","screenshot_saving","social_media_posting_anxiety","online_identity","fake_account","commenting_behavior","online_argument","influencer_trust","parasocial_attachment","accounts_followed","ai_tool_usage","ai_dependence","ai_tasks_used","online_shopping_after_midnight","content_creation_aspiration","trend_adoption","viral_content","information_overload","digital_fatigue","digital_detox","app_switching","device_upgrade","productivity_app_usage","online_learning_consistency"],
    "🌱 Environment & Civic":       ["eco_consciousness","recycles_","buys_eco","reduces_plastic","follows_climate","vegan_for_environment","carbon_footprint","uses_reusable","interested_in_solar","participates_in_activism","votes_in_elections","donates_to_charity","monthly_charity","charity_type","volunteers_in_community","signs_petitions","follows_politics","believes_system","community_involvement"],
}
ALL_DOMAINS = list(DOMAIN_MAP.keys())

def match_columns(df, prefixes):
    matched, seen = [], set()
    for col in df.columns:
        for p in prefixes:
            if (col.startswith(p) or p in col) and col not in seen:
                matched.append(col); seen.add(col); break
    return matched

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    num_records = st.slider("Profiles", 1, 500, 50)
    seed = st.number_input("Seed (0=random)", min_value=0, value=0)
    generate_btn = st.button("🚀 Generate", use_container_width=True)
    st.divider()
    st.header("🗂️ Domain Filter")
    select_all = st.checkbox("All domains", value=True)
    selected_domains = ALL_DOMAINS if select_all else st.multiselect("Pick domains", ALL_DOMAINS, default=ALL_DOMAINS[:4])
    st.divider()
    search_col = st.text_input("🔍 Column search")
    uploaded = st.file_uploader("📂 Upload CSV", type=["csv"])

if "df_full" not in st.session_state: st.session_state.df_full = None
if "error"   not in st.session_state: st.session_state.error   = None

if uploaded:
    try:    st.session_state.df_full = pd.read_csv(uploaded); st.session_state.error = None
    except Exception as e: st.session_state.error = str(e)

if generate_btn:
    with st.spinner(f"Generating {num_records} profiles..."):
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            from core.profile_builder import generate_profile
            if seed: random.seed(seed)
            st.session_state.df_full = pd.DataFrame([generate_profile(i+1) for i in range(num_records)])
            st.session_state.error = None
        except Exception as e:
            st.session_state.error = str(e)

if st.session_state.error:
    st.error(f"❌ {st.session_state.error}")

df_full = st.session_state.df_full

if df_full is not None:
    # Domain filter
    if not select_all and selected_domains:
        keep = []
        for d in selected_domains: keep += match_columns(df_full, DOMAIN_MAP[d])
        cols = [c for c in dict.fromkeys(keep) if c in df_full.columns]
        df = df_full[cols] if cols else df_full
    else:
        df = df_full

    # Column search
    if search_col:
        matched = [c for c in df.columns if search_col.lower() in c.lower()]
        if matched: df = df[matched]

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Profiles", len(df_full))
    c2.metric("Total Columns", len(df_full.columns))
    c3.metric("Shown Columns", len(df.columns))
    c4.metric("Domains Active", len(selected_domains) if not select_all else len(ALL_DOMAINS))

    tab1,tab2,tab3,tab4,tab5 = st.tabs(["📋 Table","👤 Profile","📊 Stats","🗂️ Domain Explorer","⬇️ Download"])

    with tab1:
        st.dataframe(df, use_container_width=True, height=520)

    with tab2:
        idx = st.slider("Profile #", 1, len(df_full), 1) - 1
        row = df_full.iloc[idx]
        st.subheader(f"{row.get('full_name','N/A')} · {row.get('age','?')} · {row.get('gender','?')} · {row.get('country_of_residence','?')}")
        for dn in selected_domains:
            dcols = match_columns(df_full, DOMAIN_MAP[dn])
            if not dcols: continue
            with st.expander(dn, expanded=False):
                items = [(c, row.get(c,"")) for c in dcols]
                for i in range(0, len(items), 3):
                    chunk = items[i:i+3]
                    cols_ui = st.columns(len(chunk))
                    for j,(k,v) in enumerate(chunk):
                        cols_ui[j].metric(k.replace("_"," ").title(), str(v)[:40])

    with tab3:
        num_df = df.select_dtypes(include="number")
        if not num_df.empty:
            st.subheader("Numeric Summary")
            st.dataframe(num_df.describe().T.round(2), use_container_width=True)
        cat_cols = df.select_dtypes(exclude="number").columns.tolist()
        if cat_cols:
            st.subheader("Categorical Distribution")
            chosen = st.selectbox("Column", cat_cols)
            vc = df[chosen].value_counts().head(20).reset_index()
            vc.columns = [chosen,"count"]
            st.bar_chart(vc.set_index(chosen))

    with tab4:
        st.subheader("Domain Column Explorer")
        dp = st.selectbox("Domain", ALL_DOMAINS)
        dc = match_columns(df_full, DOMAIN_MAP[dp])
        st.caption(f"{len(dc)} columns")
        if dc: st.dataframe(df_full[dc].head(10), use_container_width=True)

    with tab5:
        st.subheader("⬇️ Download Filtered View")
        ca, cb = st.columns(2)
        with ca:
            st.download_button("⬇️ CSV (filtered)", df.to_csv(index=False).encode(), "profiles_filtered.csv","text/csv", use_container_width=True)
        with cb:
            st.download_button("⬇️ JSON (filtered)", df.to_json(orient="records",indent=2).encode(), "profiles_filtered.json","application/json", use_container_width=True)
        st.divider()
        st.caption("Full dataset:")
        cc, cd = st.columns(2)
        with cc:
            st.download_button("⬇️ Full CSV", df_full.to_csv(index=False).encode(), "profiles_full.csv","text/csv", use_container_width=True)
        with cd:
            st.download_button("⬇️ Full JSON", df_full.to_json(orient="records",indent=2).encode(), "profiles_full.json","application/json", use_container_width=True)
else:
    st.info("👈 Click Generate or upload a CSV to get started.")
