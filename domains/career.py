"""
CAREER & WORK — DEEP DOMAIN
Job history depth, salary history, promotions, interviews, workplace culture,
burnout, skills, side income, retirement planning, work-life balance.
"""
import random

WORK_ENVIRONMENTS = ["Open-plan office","Private office","Co-working space","Fully remote",
                      "Hybrid (2–3 days office)","Factory / Warehouse","Outdoor / Field",
                      "Retail floor","Hospital / Clinic","Construction site","Home office"]
MANAGEMENT_STYLES = ["Micromanager","Hands-off / Laissez-faire","Servant leader",
                      "Democratic / Collaborative","Visionary / Transformational","Pacesetter"]
SKILLS_POOL = ["Python","Excel","SQL","Project management","Public speaking","Graphic design",
               "Sales","Customer service","Data analysis","Machine learning","Leadership",
               "Financial modelling","Copywriting","Video editing","SEO","Social media marketing",
               "Negotiation","Accounting","Legal research","Medical diagnosis","Teaching",
               "Electrical wiring","Plumbing","Carpentry","Cooking","Photography"]
CAREER_CHALLENGES = ["Glass ceiling","Pay gap","Toxic workplace","Lack of growth",
                      "Skills mismatch","Age discrimination","Gender discrimination","No challenge",
                      "Burnout","Office politics","Poor management","None"]

def generate_career_deep(age: int, financial_class: str, education: str,
                          employment: dict, personality: dict) -> dict:
    conscientiousness = personality["personality_conscientiousness"]
    ambition = personality["ambition_score"]
    neuroticism = personality["personality_neuroticism"]
    extraversion = personality["personality_extraversion"]

    status = employment["employment_status"]
    yoe = employment["years_of_experience"]
    openess = personality["personality_openness"]

    # ── Job history ──────────────────────────────────────────────────────────
    jobs_held = max(0, int(random.gauss(yoe/3 + 1, 1.2)))
    avg_tenure_months = round((yoe * 12) / max(1, jobs_held), 1) if jobs_held > 0 else 0
    job_hopper = avg_tenure_months < 18 and jobs_held > 2
    was_ever_fired = random.random() < (0.08 + (1-conscientiousness)*0.12)
    was_ever_laid_off = random.random() < 0.18

    # ── Salary history ───────────────────────────────────────────────────────
    salary_growth_pct = round(random.gauss(
        4 + ambition*6 + conscientiousness*3, 2.5
    ), 1)  # annual average % raise
    received_promotion = random.random() < (ambition*0.6 + conscientiousness*0.3)
    promotions_count = random.choices([0,1,2,3,4,5], weights=[30,25,20,12,8,5])[0] if received_promotion else 0
    negotiated_salary = random.random() < (0.3 + ambition*0.4 + extraversion*0.2)
    negotiation_success_rate = round(random.uniform(0.4, 0.9), 2) if negotiated_salary else 0

    # ── Current job details ──────────────────────────────────────────────────
    work_env = random.choice(WORK_ENVIRONMENTS)
    if employment.get("remote_work") == "Fully remote":
        work_env = "Home office"
    elif employment.get("remote_work") == "Hybrid":
        work_env = "Hybrid (2–3 days office)"

    direct_reports = 0
    if employment.get("managerial_role"):
        direct_reports = random.choices([1,2,3,5,8,12,20,50],
                                         weights=[10,15,20,25,15,8,5,2])[0]

    management_style = random.choice(MANAGEMENT_STYLES) if direct_reports > 0 else "N/A"
    boss_relationship = random.choices(["Excellent","Good","Neutral","Strained","Toxic"],
                                        weights=[20,30,25,15,10])[0]

    # ── Skills ───────────────────────────────────────────────────────────────
    n_skills = random.choices([1,2,3,4,5,6,8,10], weights=[5,10,18,22,20,12,8,5])[0]
    top_skills = random.sample(SKILLS_POOL, min(n_skills, len(SKILLS_POOL)))

    # ── Burnout & wellbeing ──────────────────────────────────────────────────
    burnout_score = round(min(10, max(1, random.gauss(
        3 + neuroticism*4 + (1-conscientiousness)*2
        + (1 if status in ["Self-employed","Gig worker"] else 0), 1.5
    ))), 1)
    work_life_balance = round(min(10, max(1, 10 - burnout_score + random.gauss(1, 1))), 1)
    overtime_hrs_per_week = random.choices([0,2,5,10,15,20,30],
                                            weights=[20,15,20,20,12,8,5])[0]
    takes_all_vacation = random.random() < (work_life_balance / 10 * 0.8)

    # ── Career challenge ──────────────────────────────────────────────────────
    challenge = random.choice(CAREER_CHALLENGES)

    # ── Freelance / gig detail ────────────────────────────────────────────────
    is_freelance = status in ["Freelancer","Self-employed","Gig worker"]
    freelance_platforms = random.sample(["Upwork","Fiverr","Toptal","Freelancer.com",
                                          "Uber","DoorDash","TaskRabbit","Etsy",
                                          "LinkedIn ProFinder","Direct clients"],
                                         k=random.randint(1,3)) if is_freelance else []
    freelance_monthly_clients = random.randint(1,20) if is_freelance else 0
    highest_single_client_revenue = round(random.uniform(100, 50000), 2) if is_freelance else 0

    # ── Retirement planning ───────────────────────────────────────────────────
    has_retirement_plan = random.random() < {
        "Very Poor":0.03,"Lower Middle Class":0.15,"Middle Class":0.45,
        "Upper Middle Class":0.75,"Upper Class":0.90,"Rich":0.97,
        "Extremely Rich":0.99,"Generational Wealth":0.99
    }.get(financial_class, 0.4)
    retirement_plan_type = random.choice(["401(k)","IRA","Pension","EPF","NPS",
                                           "Personal savings only","None"]) if has_retirement_plan else "None"
    monthly_retirement_contribution = round(random.uniform(50, 2000), 2) if has_retirement_plan else 0
    expected_retirement_age = random.choices([45,50,55,60,65,70,75],
                                              weights=[3,5,10,20,35,18,9])[0]

    # ── Professional development ──────────────────────────────────────────────
    conferences_per_year = random.choices([0,1,2,3,5], weights=[40,25,18,12,5])[0]
    reads_industry_news_daily = random.random() < (ambition*0.6 + conscientiousness*0.3)
    has_professional_certification = employment.get("professional_certifications", 0) > 0
    actively_job_searching = random.random() < 0.15 if status == "Employed full-time" else random.random() < 0.55

    return {
        "jobs_held_in_career": jobs_held,
        "avg_job_tenure_months": avg_tenure_months,
        "is_job_hopper": job_hopper,
        "was_ever_fired": was_ever_fired,
        "was_ever_laid_off": was_ever_laid_off,
        "salary_avg_annual_growth_pct": salary_growth_pct,
        "received_promotion": received_promotion,
        "number_of_promotions": promotions_count,
        "has_negotiated_salary": negotiated_salary,
        "salary_negotiation_success_rate": negotiation_success_rate,
        "work_environment_type": work_env,
        "direct_reports_count": direct_reports,
        "management_style_used": management_style,
        "relationship_with_boss": boss_relationship,
        "top_professional_skills": "; ".join(top_skills),
        "burnout_score": burnout_score,
        "work_life_balance_score": work_life_balance,
        "overtime_hours_per_week": overtime_hrs_per_week,
        "takes_all_vacation_days": takes_all_vacation,
        "career_challenge": challenge,
        "is_freelance_or_gig": is_freelance,
        "freelance_platforms": "; ".join(freelance_platforms) if freelance_platforms else "None",
        "freelance_monthly_clients": freelance_monthly_clients,
        "highest_single_client_revenue_usd": highest_single_client_revenue,
        "has_retirement_plan": has_retirement_plan,
        "retirement_plan_type": retirement_plan_type,
        "monthly_retirement_contribution_usd": monthly_retirement_contribution,
        "expected_retirement_age": expected_retirement_age,
        "attends_conferences_per_year": conferences_per_year,
        "reads_industry_news_daily": reads_industry_news_daily,
        "has_professional_certification": has_professional_certification,
        "actively_job_searching": actively_job_searching,
        "dream_job": random.choice(["Current job","Entrepreneur","Artist/Creative","Doctor",
                                     "Engineer","Teacher","Athlete","Chef","Traveller/Content creator",
                                     "Investor","Politician","Scientist","Undefined"]),
        "willing_to_relocate_for_job": random.random() < (ambition*0.5 + openess*0.3)
        if "openness" not in dir() else random.random() < 0.35,
    }