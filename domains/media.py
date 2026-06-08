"""
CONTENT CONSUMPTION & MEDIA DOMAIN
Covers: Social media usage, OTT/streaming, gaming, news, reading, music,
        podcasts. Correlates with age, tech_savviness, personality, class.
"""

import random

SOCIAL_PLATFORMS = ["Instagram", "Facebook", "TikTok", "Twitter/X", "LinkedIn", "Snapchat", "YouTube", "Pinterest", "Reddit", "WhatsApp", "Telegram", "BeReal", "Discord", "Threads"]
OTT_PLATFORMS = ["Netflix", "Amazon Prime", "Disney+", "HBO Max", "Hulu", "Apple TV+", "Peacock", "Paramount+", "Hotstar", "SonyLIV", "ZEE5", "Crunchyroll", "Twitch"]
MUSIC_PLATFORMS = ["Spotify", "Apple Music", "YouTube Music", "Amazon Music", "Tidal", "SoundCloud", "Gaana", "JioSaavn", "No streaming (local files)"]
NEWS_SOURCES = ["Online news sites", "Social media", "Television", "Newspaper (print)", "Podcasts", "Word of mouth", "Does not follow news"]
GENRES = ["Action", "Comedy", "Drama", "Horror", "Sci-Fi", "Romance", "Documentary", "Thriller", "Animation", "Reality TV", "News", "True Crime", "Fantasy", "Sports"]
GAMING_TYPES = ["Mobile gaming", "PC gaming", "Console gaming", "Casual games", "MMORPGs", "FPS/Shooters", "Strategy games", "Puzzle games", "Battle Royale", "Sports games", "No gaming"]
READING_TYPES = ["Fiction", "Non-fiction", "Self-help", "Academic/Research", "Comics/Manga", "News articles", "Blogs", "Does not read"]


def generate_social_media(age: int, extraversion: float, tech_savviness: float) -> dict:
    # Platform preference by age
    if age < 20:
        platform_weights = [20, 5, 30, 5, 1, 15, 10, 2, 2, 5, 2, 3, 5, 2]
    elif age < 30:
        platform_weights = [25, 8, 20, 10, 10, 8, 10, 3, 5, 8, 5, 2, 4, 2]
    elif age < 45:
        platform_weights = [15, 20, 8, 10, 15, 3, 12, 5, 5, 15, 7, 1, 3, 1]
    elif age < 60:
        platform_weights = [8, 30, 3, 5, 12, 1, 15, 8, 3, 25, 10, 0.5, 2, 1]
    else:
        platform_weights = [5, 35, 1, 2, 5, 0.5, 20, 8, 1, 30, 10, 0.2, 1, 0.5]

    n_platforms = random.choices([0, 1, 2, 3, 4, 5, 6], weights=[3, 10, 20, 25, 22, 15, 5])[0]
    platforms_used = random.choices(SOCIAL_PLATFORMS, weights=platform_weights, k=min(n_platforms, len(SOCIAL_PLATFORMS)))
    platforms_used = list(set(platforms_used))

    daily_social_time = round(max(0, random.gauss(
        0.5 + extraversion * 3 + tech_savviness * 2 - (age / 80), 0.8
    )), 1)

    primary_platform = random.choice(platforms_used) if platforms_used else "None"
    content_type = random.choice(["Memes / Humor", "News / Politics", "Lifestyle / Fashion", "Tech", "Food", "Travel", "Fitness", "Gaming", "Educational", "Entertainment"])

    return {
        "social_platforms_used": "; ".join(platforms_used) if platforms_used else "None",
        "primary_social_platform": primary_platform,
        "daily_social_media_time_hr": daily_social_time,
        "social_content_preference": content_type,
        "is_content_creator": random.random() < (extraversion * 0.2 + tech_savviness * 0.1),
        "creator_platform": random.choice(["YouTube", "Instagram", "TikTok", "Blog", "Podcast", "None"]),
        "follower_count_range": random.choice(["0–100", "100–1K", "1K–10K", "10K–100K", "100K+", "N/A"]),
        "posts_per_week": random.choices([0, 1, 2, 3, 5, 7, 14], weights=[15, 20, 25, 20, 10, 7, 3])[0],
    }


def generate_content(age: int, financial_class: str, personality: dict) -> dict:
    tech_savviness = personality["tech_savviness"]
    openness = personality["personality_openness"]
    extraversion = personality["personality_extraversion"]
    conscientiousness = personality["personality_conscientiousness"]

    # OTT
    ott_prob = {
        "Very Poor": 0.25, "Lower Middle Class": 0.5, "Middle Class": 0.75,
        "Upper Middle Class": 0.88, "Upper Class": 0.92, "Rich": 0.95,
        "Extremely Rich": 0.97, "Generational Wealth": 0.96,
    }.get(financial_class, 0.7)
    n_ott = random.randint(0, 5) if random.random() < ott_prob else 0
    ott_services = random.sample(OTT_PLATFORMS, min(n_ott, len(OTT_PLATFORMS)))

    # Hours of TV/streaming per day
    ott_hours = round(max(0, random.gauss(
        2 + (1 - conscientiousness) * 2 + (1 - age / 120), 0.8
    )), 1)

    # Favorite genres (correlated with openness)
    if openness > 0.7:
        genre_pool = ["Documentary", "Sci-Fi", "Drama", "Fantasy", "True Crime", "Thriller"]
    elif age > 50:
        genre_pool = ["Drama", "News", "Romance", "Comedy", "Reality TV"]
    elif age < 25:
        genre_pool = ["Action", "Comedy", "Horror", "Sci-Fi", "Animation", "Fantasy"]
    else:
        genre_pool = GENRES
    fav_genres = random.sample(genre_pool, min(3, len(genre_pool)))

    # Gaming
    gamer_prob = 0.1 + (0.5 if age < 30 else 0) + tech_savviness * 0.2
    is_gamer = random.random() < gamer_prob
    gaming_type = random.choice(GAMING_TYPES) if is_gamer else "No gaming"
    gaming_hours_per_week = round(random.gauss(10, 4), 1) if is_gamer else 0

    # Music
    music_platform = random.choice(MUSIC_PLATFORMS)
    if age > 55: music_platform = random.choice(["Apple Music", "No streaming (local files)", "YouTube Music"])
    genres_music = random.sample(
        ["Pop", "Rock", "Hip-Hop/Rap", "Classical", "Jazz", "Electronic", "R&B", "Country", "Indie", "Metal", "Folk", "Reggae", "K-Pop", "Bollywood"],
        k=random.randint(1, 4)
    )

    # News consumption
    news_source = random.choice(NEWS_SOURCES)
    if age > 55: news_source = random.choice(["Television", "Newspaper (print)", "Online news sites"])
    if age < 25: news_source = random.choice(["Social media", "Podcasts", "Online news sites"])

    follows_news_daily = random.choices(["Yes", "No"], weights=[60, 40])[0]

    # Reading
    reads = random.random() < (0.3 + openness * 0.4 + conscientiousness * 0.2)
    read_type = random.choice(READING_TYPES) if reads else "Does not read"
    books_per_year = random.choices([0, 1, 2, 5, 10, 20, 50], weights=[30, 20, 20, 15, 8, 5, 2])[0] if reads else 0

    # Podcast listener
    listens_podcasts = random.random() < (0.2 + openness * 0.2 + (0.1 if age > 25 else 0))
    podcast_category = random.choice(["True Crime", "Business", "Comedy", "Health", "Technology", "Politics", "Personal development", "Science", "Sports", "None"]) if listens_podcasts else "None"

    social = generate_social_media(age, extraversion, tech_savviness)

    return {
        **social,
        "ott_services": "; ".join(ott_services) if ott_services else "None",
        "daily_streaming_hours": ott_hours,
        "favorite_genres": "; ".join(fav_genres),
        "is_gamer": is_gamer,
        "gaming_type": gaming_type,
        "gaming_hours_per_week": gaming_hours_per_week,
        "music_platform": music_platform,
        "favorite_music_genres": "; ".join(genres_music),
        "news_source": news_source,
        "follows_news_daily": follows_news_daily,
        "reads_books": reads,
        "reading_type": read_type,
        "books_per_year": books_per_year,
        "listens_to_podcasts": listens_podcasts,
        "podcast_category": podcast_category,
        "attends_live_events": random.choices(["Yes", "No", "Rarely"], weights=[25, 50, 25])[0],
        "binge_watching_habit": random.choices(["Never", "Occasionally", "Frequently", "Always"], weights=[20, 35, 30, 15])[0],
    }