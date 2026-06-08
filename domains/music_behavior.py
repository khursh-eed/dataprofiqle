"""
MUSIC & LISTENING BEHAVIOR DOMAIN
Listening habits, genre preferences, mood-based listening, concert interest.
Correlates with: personality, age, financial class, extraversion, openness.
"""
import random

MUSIC_DISCOVERY_METHODS = ["Algorithm (Spotify/YT)","Friends/word of mouth","TikTok/Reels",
                            "Radio","Music blogs/critics","Random exploration","Concerts/live",
                            "Artist rabbit holes","Playlist sharing","Rarely discovers new music"]

PLAYLIST_STYLES = ["Highly curated (named, organised)","Loose by mood","One giant dump playlist",
                    "Relies entirely on algorithm","No playlists — just shuffle","Multiple theme playlists"]

def generate_music_behavior(age: int, personality: dict, financial_class: str) -> dict:
    openness       = personality["personality_openness"]
    extraversion   = personality["personality_extraversion"]
    conscientiousness = personality["personality_conscientiousness"]
    neuroticism    = personality["personality_neuroticism"]
    tech_savviness = personality["tech_savviness"]
    adventure      = personality["adventure_seeking"]

    # ── Listening behaviour ───────────────────────────────────────────────────
    music_while_working = random.choices(
        ["Always","Usually","Sometimes","Rarely","Never","Only instrumentals/lo-fi"],
        weights=[25, 20, 20, 15, 10, 10]
    )[0]

    music_while_sleeping = random.choices(
        ["Every night","Often","Occasionally","Rarely","Never"],
        weights=[15, 15, 20, 20, 30]
    )[0]

    lyric_vs_beat = random.choices(
        ["Strongly lyric-focused","Mostly lyric-focused","Balanced","Mostly beat-focused","Strongly beat-focused"],
        weights=[20, 20, 25, 20, 15]
    )[0]

    mood_based_listening = random.choices(
        ["Strictly mood-based (different playlist every mood)",
         "Mostly mood-based","Somewhat","Rarely mood-based","Same music always"],
        weights=[25, 30, 25, 12, 8]
    )[0]

    playlist_habit = random.choices(PLAYLIST_STYLES, weights=[20,25,20,15,10,10])[0]
    if conscientiousness > 0.7:
        playlist_habit = random.choices(PLAYLIST_STYLES, weights=[40,25,10,10,5,10])[0]

    discovery_freq = random.choices(
        ["Daily (always hunting new music)","Weekly","Monthly","A few times a year","Rarely — sticks to known artists"],
        weights=[max(1,openness*25), 25, 20, 15, max(1,(1-openness)*20)]
    )[0]

    discovery_method = random.choices(MUSIC_DISCOVERY_METHODS,
                                       weights=[30,12,18,8,5,5,5,7,5,5])[0]

    nostalgic_pref = round(min(10, max(1,
        random.gauss(3 + (age/15) + neuroticism*2, 1.5)
    )), 1)

    concert_interest = round(min(10, max(1,
        random.gauss(extraversion*7 + 2 - (age/120), 1.5)
    )), 1)

    concerts_attended_lifetime = random.choices(
        [0,1,2,3,5,8,12,20,30,50],
        weights=[10,12,15,15,18,12,8,5,3,2]
    )[0]

    monthly_music_spend_usd = round(random.uniform(0, 200) * {
        "Very Poor":0.1,"Lower Middle Class":0.4,"Middle Class":0.9,
        "Upper Middle Class":1.5,"Upper Class":2.5,"Rich":4.0,
        "Extremely Rich":7.0,"Generational Wealth":8.0
    }.get(financial_class, 1.0), 2)

    hours_music_per_day = round(min(16, max(0,
        random.gauss(3 + extraversion*2 + (1-conscientiousness)*1.5, 1.2)
    )), 1)

    # ── Genre preferences (0–10 score each) ──────────────────────────────────
    def _g(base, std=1.5): return round(min(10, max(0, random.gauss(base, std))), 1)

    # Age adjustments
    age_factor_rap  = max(0, 1 - (age - 25) / 40) if age > 25 else 1.0
    age_factor_edm  = max(0, 1 - (age - 30) / 40) if age > 30 else 1.0
    age_factor_class = min(1, (age - 20) / 50) if age > 20 else 0.1

    genre_classical   = _g(2 + openness*4 + age_factor_class*3)
    genre_indie       = _g(2 + openness*5 + (1-extraversion)*2)
    genre_rap_hiphop  = _g(4 + extraversion*2 + age_factor_rap*3)
    genre_edm         = _g(3 + extraversion*3 + adventure*2 + age_factor_edm*2)
    genre_lofi        = _g(3 + (1-extraversion)*3 + conscientiousness*2)
    genre_pop         = _g(5 + extraversion*2)
    genre_rock        = _g(4 + adventure*2)
    genre_jazz        = _g(1 + openness*4 + age_factor_class*2)
    genre_country     = _g(3)
    genre_kpop        = _g(2 + (1 if age < 28 else 0)*3 + extraversion*1.5)
    genre_rnb_soul    = _g(4 + extraversion*1.5)
    genre_metal       = _g(2 + personality["adventure_seeking"]*3 + (1-personality["personality_agreeableness"])*2)

    devotional_music_freq = random.choices(
        ["Never","Rarely","Occasionally","Regularly","Daily"],
        weights=[35, 20, 18, 15, 12]
    )[0]

    sad_music_pref = round(min(10, max(0,
        random.gauss(neuroticism*5 + 2, 1.5)
    )), 1)

    aggressive_music_pref = round(min(10, max(0,
        random.gauss(personality["adventure_seeking"]*4 + (1-personality["personality_agreeableness"])*3, 1.5)
    )), 1)

    # Derived flags
    is_audiophile = random.random() < (openness*0.3 + conscientiousness*0.2 +
                                        (0.2 if financial_class not in ["Very Poor","Lower Middle Class"] else 0))
    owns_vinyl    = random.random() < (0.05 + openness*0.2 + (age > 30)*0.1)
    uses_hi_fi_equipment = is_audiophile and random.random() < 0.7
    syncs_music_to_mood  = random.random() < (neuroticism*0.4 + 0.2)
    skips_songs_often    = random.random() < (personality["impulsiveness"]*0.6)
    repeat_one_habit     = random.random() < 0.25

    return {
        # Listening behavior
        "music_while_working": music_while_working,
        "music_while_sleeping": music_while_sleeping,
        "lyric_vs_beat_focus": lyric_vs_beat,
        "mood_based_listening": mood_based_listening,
        "playlist_organisation_habit": playlist_habit,
        "music_discovery_frequency": discovery_freq,
        "music_discovery_method": discovery_method,
        "nostalgic_music_preference_score": nostalgic_pref,
        "concert_attendance_interest_score": concert_interest,
        "concerts_attended_lifetime": concerts_attended_lifetime,
        "daily_music_hours": hours_music_per_day,
        "monthly_music_spend_usd": monthly_music_spend_usd,
        "is_audiophile": is_audiophile,
        "owns_vinyl_records": owns_vinyl,
        "uses_hi_fi_equipment": uses_hi_fi_equipment,
        "syncs_music_to_mood": syncs_music_to_mood,
        "skips_songs_frequently": skips_songs_often,
        "repeat_one_song_habit": repeat_one_habit,

        # Genre scores (0–10)
        "genre_pref_classical": genre_classical,
        "genre_pref_indie": genre_indie,
        "genre_pref_rap_hiphop": genre_rap_hiphop,
        "genre_pref_edm": genre_edm,
        "genre_pref_lofi": genre_lofi,
        "genre_pref_pop": genre_pop,
        "genre_pref_rock": genre_rock,
        "genre_pref_jazz": genre_jazz,
        "genre_pref_country": genre_country,
        "genre_pref_kpop": genre_kpop,
        "genre_pref_rnb_soul": genre_rnb_soul,
        "genre_pref_metal": genre_metal,
        "devotional_music_frequency": devotional_music_freq,
        "sad_music_preference_score": sad_music_pref,
        "aggressive_music_preference_score": aggressive_music_pref,
    }
