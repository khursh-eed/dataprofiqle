"""
COGNITIVE & LEARNING STYLE DOMAIN
Visual learner, attention span, deep work, multitasking, memory, routine etc.
Correlates with: personality (Big Five), age, education, profession.
"""
import random


def generate_cognitive_style(age: int, education: str, personality: dict) -> dict:
    openness          = personality["personality_openness"]
    conscientiousness = personality["personality_conscientiousness"]
    neuroticism       = personality["personality_neuroticism"]
    extraversion      = personality["personality_extraversion"]
    impulsiveness     = personality["impulsiveness"]
    curiosity         = personality["curiosity_score"]
    self_discipline   = personality["self_discipline"]
    creativity        = personality["creativity_score"]
    ambition          = personality["ambition_score"]

    def _s(base, std=1.4): return round(min(10, max(1, random.gauss(base, std))), 1)

    # ── Learning style ────────────────────────────────────────────────────────
    visual_score     = _s(openness*5 + creativity*3 + 2)
    auditory_score   = _s(extraversion*4 + 3)
    kinesthetic_score= _s(5)
    reading_writing  = _s(conscientiousness*5 + 3)

    # Dominant learning style from the four
    scores = {
        "Visual":          visual_score,
        "Auditory":        auditory_score,
        "Kinesthetic":     kinesthetic_score,
        "Reading/Writing": reading_writing,
    }
    dominant_learning_style = max(scores, key=scores.get)

    # ── Attention & focus ─────────────────────────────────────────────────────
    # Attention span decreases with impulsiveness and neuroticism, rises with age up to ~45
    attention_base = (
        5
        + conscientiousness * 3
        - impulsiveness * 2.5
        - neuroticism * 1.5
        + min(1.5, (age - 15) / 30) if age > 15 else 0
    )
    attention_span_score = _s(attention_base)

    deep_work_ability = _s(
        conscientiousness * 4 + self_discipline * 3 + (1 - impulsiveness) * 2 + 1
    )

    multitasking_preference = random.choices(
        ["Strongly prefers single-task",
         "Prefers single-task but can multitask",
         "Neutral",
         "Prefers multitasking",
         "Thrives on multitasking"],
        weights=[
            max(1, conscientiousness * 20 + (1 - extraversion) * 10),
            25, 20,
            max(1, extraversion * 15 + impulsiveness * 10),
            max(1, extraversion * 10 + impulsiveness * 15),
        ]
    )[0]

    # ── Curiosity & exploration ───────────────────────────────────────────────
    curiosity_index       = _s(openness * 6 + curiosity * 3 + 1)
    experimentation_tend  = _s(openness * 5 + creativity * 3 + (1 - conscientiousness) * 2)
    adaptability_to_change= _s(openness * 5 + (1 - neuroticism) * 3 + 2)

    # ── Thinking style ────────────────────────────────────────────────────────
    analytical_thinking   = _s(conscientiousness * 4 + (1 - impulsiveness) * 3 + 3)
    creativity_tendency   = _s(creativity * 6 + openness * 3 + 1)

    thinking_style = random.choices(
        ["Divergent (big picture, ideas)", "Convergent (detail, solutions)",
         "Systems thinker", "Intuitive", "Linear/sequential", "Mixed"],
        weights=[
            openness * 20,
            conscientiousness * 20,
            max(1, (openness + conscientiousness) * 10),
            max(1, (1 - conscientiousness) * 15),
            max(1, conscientiousness * 15),
            20,
        ]
    )[0]

    # ── Memory & retention ────────────────────────────────────────────────────
    memory_retention_style = random.choices(
        ["Visual (pictures/diagrams)", "Verbal (words/lists)",
         "Episodic (stories/events)", "Procedural (muscle memory)",
         "Associative (linking concepts)", "Poor retention generally"],
        weights=[25, 20, 20, 12, 15, 8]
    )[0]

    memory_strength = _s(
        conscientiousness * 3 + (1 - neuroticism) * 2 + 4
        - max(0, (age - 50) / 20)
    )

    # ── Learning speed ────────────────────────────────────────────────────────
    learning_speed = random.choices(
        ["Very fast (picks up quickly)", "Fast", "Average", "Slow but thorough", "Struggles to learn new things"],
        weights=[
            max(1, openness * 15 + ambition * 10),
            25, 30,
            max(1, conscientiousness * 15),
            max(1, (1 - openness) * 10),
        ]
    )[0]

    # ── Routine vs novelty ────────────────────────────────────────────────────
    routine_preference = _s((1 - openness) * 5 + conscientiousness * 3 + 2)

    prefers_structured_environment = random.choices(
        ["Strongly structured", "Mostly structured", "Neutral",
         "Mostly flexible", "Fully flexible/chaotic"],
        weights=[
            max(1, conscientiousness * 25),
            25, 20,
            max(1, openness * 20),
            max(1, openness * 10 + impulsiveness * 10),
        ]
    )[0]

    # ── Education style preferences ───────────────────────────────────────────
    prefers_self_directed_learning = random.random() < (openness * 0.5 + ambition * 0.3)
    prefers_collaborative_learning = random.random() < (extraversion * 0.5 + 0.2)
    thrives_under_deadline_pressure = random.choices(
        ["Yes — needs pressure", "Somewhat", "No — prefers no pressure"],
        weights=[max(1, impulsiveness * 30 + neuroticism * 20), 35, max(1, (1 - neuroticism) * 30)]
    )[0]

    note_taking_style = random.choice([
        "Detailed linear notes", "Mind maps", "Bullet points only",
        "Voice memos", "Does not take notes", "Digital tools (Notion/Obsidian)",
        "Drawings/sketches", "Highlighter-heavy"
    ])

    # ── Work & productivity cognition ─────────────────────────────────────────
    problem_solving_style = random.choices(
        ["Trial and error", "Research thoroughly first", "Ask for help",
         "Intuition-driven", "Systematic elimination", "Collaborative brainstorm"],
        weights=[
            impulsiveness * 20,
            conscientiousness * 25,
            max(1, (1 - self_discipline) * 15),
            max(1, openness * 15),
            conscientiousness * 15,
            max(1, extraversion * 10),
        ]
    )[0]

    information_processing = random.choices(
        ["Fast and impulsive", "Fast and careful", "Slow and thorough", "Selective/skims first"],
        weights=[
            max(1, impulsiveness * 30),
            max(1, conscientiousness * 25),
            max(1, (1 - impulsiveness) * 25 + conscientiousness * 10),
            20,
        ]
    )[0]

    return {
        # Learning style
        "learning_style_visual_score":          visual_score,
        "learning_style_auditory_score":        auditory_score,
        "learning_style_kinesthetic_score":     kinesthetic_score,
        "learning_style_reading_writing_score": reading_writing,
        "dominant_learning_style":              dominant_learning_style,

        # Attention & focus
        "attention_span_score":       attention_span_score,
        "deep_work_ability_score":    deep_work_ability,
        "multitasking_preference":    multitasking_preference,

        # Curiosity & adaptability
        "curiosity_index":             curiosity_index,
        "experimentation_tendency":    experimentation_tend,
        "adaptability_to_change_score":adaptability_to_change,

        # Thinking
        "analytical_thinking_score":  analytical_thinking,
        "creativity_tendency_score":  creativity_tendency,
        "thinking_style":             thinking_style,

        # Memory
        "memory_retention_style":     memory_retention_style,
        "memory_strength_score":      memory_strength,

        # Learning speed & structure
        "learning_speed":                    learning_speed,
        "routine_preference_score":          routine_preference,
        "prefers_structured_environment":    prefers_structured_environment,
        "prefers_self_directed_learning":    prefers_self_directed_learning,
        "prefers_collaborative_learning":    prefers_collaborative_learning,
        "thrives_under_deadline_pressure":   thrives_under_deadline_pressure,
        "note_taking_style":                 note_taking_style,

        # Problem solving
        "problem_solving_style":      problem_solving_style,
        "information_processing_style":information_processing,
    }
