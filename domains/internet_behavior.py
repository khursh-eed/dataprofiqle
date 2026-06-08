"""
INTERNET & ALGORITHMIC BEHAVIOR DOMAIN — 43 columns
Doomscrolling, short-form addiction, notification habits, digital identity,
parasocial relationships, AI dependence, digital fatigue, and more.
Correlates with: age, tech_savviness, neuroticism, impulsiveness, extraversion, openness.
"""
import random


def generate_internet_behavior(age: int, personality: dict, financial_class: str) -> dict:
    tech_savviness  = personality["tech_savviness"]
    neuroticism     = personality["personality_neuroticism"]
    impulsiveness   = personality["impulsiveness"]
    extraversion    = personality["personality_extraversion"]
    openness        = personality["personality_openness"]
    conscientiousness = personality["personality_conscientiousness"]
    self_discipline = personality["self_discipline"]
    social_influence= personality["social_influence_score"]
    ambition        = personality["ambition_score"]

    def _s(base, std=1.4): return round(min(10, max(1, random.gauss(base, std))), 1)
    def _p(p): return random.random() < p

    # Youth boost: age < 30 spends more time online
    youth = max(0, 1 - (age - 25) / 40) if age > 25 else 1.0

    # ── Scrolling & consumption ────────────────────────────────────────────────
    doomscrolling_freq = random.choices(
        ["Never", "Rarely", "Occasionally", "Daily", "Multiple times daily", "Almost constant"],
        weights=[
            max(1, (1 - neuroticism) * 20 + self_discipline * 15),
            15, 20,
            max(1, neuroticism * 20 + impulsiveness * 10),
            max(1, neuroticism * 15 + impulsiveness * 10),
            max(1, neuroticism * 5),
        ]
    )[0]

    reels_short_form_addiction = _s(impulsiveness * 5 + youth * 3 + neuroticism * 2)

    preferred_content_length = random.choices(
        ["Under 30 seconds (Reels/Shorts)",
         "1–5 minutes",
         "5–15 minutes",
         "15–30 minutes",
         "30–60 minutes (long-form)",
         "60+ minutes (documentary/podcast)"],
        weights=[
            max(1, impulsiveness * 20 + youth * 15),
            25, 20, 15,
            max(1, conscientiousness * 15 + openness * 10),
            max(1, openness * 10 + (1 - impulsiveness) * 10),
        ]
    )[0]

    notification_check_freq = random.choices(
        ["Immediately (within seconds)", "Every few minutes", "Hourly",
         "A few times a day", "Once or twice a day", "Rarely checks"],
        weights=[
            max(1, neuroticism * 20 + impulsiveness * 15),
            max(1, neuroticism * 15 + extraversion * 10),
            20, 20,
            max(1, conscientiousness * 15),
            max(1, (1 - neuroticism) * 10),
        ]
    )[0]

    multi_device_usage = random.choices(
        ["One device at a time", "2 devices occasionally", "2 devices regularly", "3+ devices simultaneously"],
        weights=[30, 25, 25, 20]
    )[0]

    # ── Privacy & browsing ────────────────────────────────────────────────────
    incognito_browsing_freq = random.choices(
        ["Never", "Rarely", "For specific things only", "Regularly", "Almost always"],
        weights=[30, 25, 25, 15, 5]
    )[0]

    # ── Social sharing ────────────────────────────────────────────────────────
    meme_sharing_freq = random.choices(
        ["Never", "Rarely", "Weekly", "Daily", "Multiple times daily"],
        weights=[
            max(1, (1 - extraversion) * 20),
            20, 30,
            max(1, extraversion * 20 + youth * 10),
            max(1, extraversion * 10 + youth * 10),
        ]
    )[0]

    screenshot_saving_habit = random.choices(
        ["Never", "Rarely", "Moderate", "Compulsive saver"],
        weights=[10, 25, 40, 25]
    )[0]

    tab_hoarding_tendency = _s(impulsiveness * 4 + openness * 3 + (1 - conscientiousness) * 2 + 1)

    # ── AI behavior ────────────────────────────────────────────────────────────
    ai_tool_usage_freq = random.choices(
        ["Never", "Rarely", "Monthly", "Weekly", "Daily", "Multiple times daily"],
        weights=[
            max(1, (1 - tech_savviness) * 30 + (5 if age > 55 else 0)),
            15, 15, 20,
            max(1, tech_savviness * 20 + (1 if age < 40 else 0) * 10),
            max(1, tech_savviness * 15 + ambition * 5),
        ]
    )[0]

    ai_dependence_tendency = _s(
        tech_savviness * 4 + (1 - self_discipline) * 2 + youth * 2 + 1
    )

    ai_tasks_used_for = random.sample(
        ["Writing/editing", "Coding", "Research", "Summarising", "Image generation",
         "Planning/scheduling", "Learning new topics", "Emotional support chat",
         "Translation", "Data analysis", "None"],
        k=random.randint(1, 4) if ai_tool_usage_freq not in ["Never", "Rarely"] else 1
    )

    # ── Shopping behavior ─────────────────────────────────────────────────────
    online_shopping_after_midnight = _p(impulsiveness * 0.4 + neuroticism * 0.15 + youth * 0.1)

    # ── Social anxiety & identity ─────────────────────────────────────────────
    social_media_posting_anxiety = _s(neuroticism * 5 + (1 - extraversion) * 3 + 2)

    online_identity_experimentation = random.choices(
        ["Never (same as offline self)",
         "Slightly more curated online",
         "Significantly different persona",
         "Multiple online identities",
         "Completely different online self"],
        weights=[
            max(1, (1 - neuroticism) * 25 + extraversion * 15),
            35,
            max(1, neuroticism * 20),
            max(1, neuroticism * 10 + (1 - extraversion) * 5),
            max(1, neuroticism * 5),
        ]
    )[0]

    fake_account_usage = random.choices(
        ["Never had one", "Had one, deleted", "Have one currently", "Multiple fake accounts"],
        weights=[65, 15, 15, 5]
    )[0]

    # ── Parasocial & influencer behavior ─────────────────────────────────────
    influencer_trust_level = _s(social_influence * 5 + (1 - conscientiousness) * 2 + 2)

    parasocial_attachment_level = _s(
        neuroticism * 3 + (1 - extraversion) * 3 + social_influence * 2 + 1
    )

    follows_count_estimate = random.choices(
        ["< 50", "50–200", "200–500", "500–1000", "1000–2000", "2000+"],
        weights=[5, 15, 25, 25, 18, 12]
    )[0]

    # ── Search & review behavior ──────────────────────────────────────────────
    search_engine_dependence = _s(tech_savviness * 3 + conscientiousness * 2 + 4)

    review_reading_depth = random.choices(
        ["Never reads reviews", "Skims star rating only", "Reads top 2–3 reviews",
         "Reads multiple reviews thoroughly", "Research obsessive (reads all)"],
        weights=[
            max(1, impulsiveness * 15),
            20, 30,
            max(1, conscientiousness * 20),
            max(1, conscientiousness * 10 + (1 - impulsiveness) * 5),
        ]
    )[0]

    # ── Commenting & arguing ──────────────────────────────────────────────────
    commenting_behavior = random.choices(
        ["Never comments", "Likes only (no text)", "Occasional friendly comments",
         "Regular commenter", "Heavy commenter/debater"],
        weights=[
            max(1, (1 - extraversion) * 20),
            25, 30,
            max(1, extraversion * 15),
            max(1, extraversion * 10 + (1 - personality["personality_agreeableness"]) * 10)
        ]
    )[0]

    online_argument_participation = random.choices(
        ["Never", "Rarely (avoid drama)", "Occasionally", "Frequently", "Seeks out debates"],
        weights=[
            max(1, personality["personality_agreeableness"] * 20),
            30, 25,
            max(1, (1 - personality["personality_agreeableness"]) * 15),
            max(1, personality["competitiveness"] * 10),
        ]
    )[0]

    # ── Content creation & trend behavior ─────────────────────────────────────
    content_creation_aspiration = _s(extraversion * 4 + ambition * 3 + youth * 2 + 1)

    trend_adoption_speed = random.choices(
        ["Innovator (first to try)", "Early adopter", "Early majority",
         "Late majority", "Laggard (last to adopt)"],
        weights=[
            max(1, openness * 10 + tech_savviness * 10),
            max(1, openness * 15 + tech_savviness * 10),
            25, 20,
            max(1, (1 - openness) * 15 + (1 - tech_savviness) * 10),
        ]
    )[0]

    viral_content_engagement = random.choices(
        ["Ignores viral trends", "Occasionally engages", "Usually engages",
         "Always watches viral content", "Actively shares viral content"],
        weights=[15, 25, 30, 20, 10]
    )[0]

    # ── Digital wellness ──────────────────────────────────────────────────────
    information_overload_feeling = _s(neuroticism * 4 + tech_savviness * 2 + impulsiveness * 2 + 1)

    digital_fatigue_score = _s(
        neuroticism * 3 + tech_savviness * 2 + (1 - self_discipline) * 2 + 2
    )

    digital_detox_attempts = random.choices(
        ["Never tried", "Thought about it but haven't", "Tried once, failed",
         "Tried once, succeeded short-term", "Regular digital detoxes"],
        weights=[
            max(1, (1 - neuroticism) * 20),
            25, 20, 20,
            max(1, conscientiousness * 15),
        ]
    )[0]

    # ── App & device habits ────────────────────────────────────────────────────
    app_switching_freq = random.choices(
        ["Focused (uses few apps)", "Moderate switching", "Frequent switching", "Constant app hopper"],
        weights=[
            max(1, conscientiousness * 25 + self_discipline * 15),
            30,
            max(1, impulsiveness * 20),
            max(1, impulsiveness * 15 + neuroticism * 10),
        ]
    )[0]

    device_upgrade_urgency = random.choices(
        ["Uses device till it dies", "Upgrades every 3–4 years",
         "Upgrades every 2 years", "Upgrades every year", "Day-one buyer"],
        weights=[
            max(1, (1 - tech_savviness) * 20),
            30, 25,
            max(1, tech_savviness * 15),
            max(1, tech_savviness * 10 + social_influence * 5),
        ]
    )[0]

    # ── Learning & productivity online ─────────────────────────────────────────
    productivity_app_usage = random.choices(
        ["None", "Basic (calendar/reminders)", "Moderate (1–2 task apps)",
         "Heavy user (full productivity stack)", "Obsessive optimizer"],
        weights=[
            max(1, (1 - conscientiousness) * 25),
            25, 30,
            max(1, conscientiousness * 15),
            max(1, conscientiousness * 5 + ambition * 5),
        ]
    )[0]

    online_learning_consistency = random.choices(
        ["Never does online courses", "Started many, finished none",
         "Finishes occasionally", "Consistent learner", "Prolific — many completions"],
        weights=[
            max(1, (1 - ambition) * 20),
            25, 25,
            max(1, conscientiousness * 20),
            max(1, conscientiousness * 10 + ambition * 10),
        ]
    )[0]

    streaming_binge_tendency = _s(
        impulsiveness * 4 + (1 - conscientiousness) * 3 + youth * 2 + 1
    )

    attention_fragmentation = _s(
        impulsiveness * 4 + tech_savviness * 2 + neuroticism * 2 + 1
    )

    return {
        # Scrolling & consumption
        "doomscrolling_frequency":          doomscrolling_freq,
        "reels_short_form_addiction_score": reels_short_form_addiction,
        "preferred_content_length":         preferred_content_length,
        "notification_check_frequency":     notification_check_freq,
        "multi_device_usage":               multi_device_usage,
        "attention_fragmentation_score":    attention_fragmentation,
        "streaming_binge_tendency_score":   streaming_binge_tendency,

        # Privacy & browsing
        "incognito_browsing_frequency":     incognito_browsing_freq,
        "tab_hoarding_tendency_score":      tab_hoarding_tendency,
        "search_engine_dependence_score":   search_engine_dependence,
        "review_reading_depth":             review_reading_depth,

        # Social sharing & identity
        "meme_sharing_frequency":           meme_sharing_freq,
        "screenshot_saving_habit":          screenshot_saving_habit,
        "social_media_posting_anxiety_score": social_media_posting_anxiety,
        "online_identity_experimentation":  online_identity_experimentation,
        "fake_account_usage":               fake_account_usage,
        "commenting_behavior":              commenting_behavior,
        "online_argument_participation":    online_argument_participation,

        # Parasocial & influencer
        "influencer_trust_level_score":     influencer_trust_level,
        "parasocial_attachment_level_score":parasocial_attachment_level,
        "accounts_followed_estimate":       follows_count_estimate,

        # AI behavior
        "ai_tool_usage_frequency":          ai_tool_usage_freq,
        "ai_dependence_tendency_score":     ai_dependence_tendency,
        "ai_tasks_used_for":                "; ".join(ai_tasks_used_for),

        # Shopping & midnight behavior
        "online_shopping_after_midnight":   online_shopping_after_midnight,

        # Content creation & trends
        "content_creation_aspiration_score":content_creation_aspiration,
        "trend_adoption_speed":             trend_adoption_speed,
        "viral_content_engagement":         viral_content_engagement,

        # Digital wellness
        "information_overload_feeling_score":information_overload_feeling,
        "digital_fatigue_score":            digital_fatigue_score,
        "digital_detox_attempts":           digital_detox_attempts,

        # App & device habits
        "app_switching_frequency":          app_switching_freq,
        "device_upgrade_urgency":           device_upgrade_urgency,

        # Learning & productivity
        "productivity_app_usage":           productivity_app_usage,
        "online_learning_consistency":      online_learning_consistency,
    }
