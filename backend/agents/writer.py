def generate_cover_letter(
    job_title: str,
    job_skills: list[str] = None,
    job_summary: str = "",
    user_profile: dict = None
):
    user_profile = user_profile or {}
    job_skills = job_skills or []

    name = user_profile.get("name", "Your Name").strip()
    experience = str(user_profile.get("experience", "")).lower()

    # -------------------------
    # Experience line
    # -------------------------
    if experience in ["", "0", "fresher", "student"]:
        exp_line = (
            "I am an early-career engineer with hands-on experience building "
            "machine learning and data-driven applications through academic and personal projects."
        )
    else:
        exp_line = f"I am a {experience} professional with relevant industry experience."

    # -------------------------
    # Role-based core paragraph
    # -------------------------
    title = job_title.lower()

    if "data scientist" in title:
        role_para = (
            "My experience includes data preprocessing, exploratory data analysis, "
            "feature engineering, and training machine learning models using Python libraries "
            "such as Pandas, NumPy, and scikit-learn. I focus on extracting meaningful insights "
            "from data and validating models using appropriate evaluation metrics."
        )

    elif "ml engineer" in title:
        role_para = (
            "I have worked on building and training machine learning models and understand "
            "the importance of reproducibility, clean pipelines, and deployment-ready solutions. "
            "My projects involved model experimentation, optimization, and integrating models "
            "into backend systems."
        )

    elif "ai engineer" in title:
        role_para = (
            "I have hands-on exposure to AI and NLP-based systems, including working with "
            "machine learning models, embeddings, and inference-driven applications. "
            "I enjoy bridging the gap between model development and real-world application."
        )

    elif "data analyst" in title:
        role_para = (
            "My background includes working with structured data using SQL and Python, "
            "performing data cleaning, analysis, and visualization to support data-driven decisions. "
            "I focus on clarity, accuracy, and communicating insights effectively."
        )

    else:
        role_para = (
            "I have a strong foundation in software development with experience building "
            "clean, modular, and maintainable applications, and I am comfortable working "
            "across backend logic and data-driven components."
        )

    # -------------------------
    # Skill alignment paragraph
    # -------------------------
    if job_skills:
        selected_skills = ", ".join(job_skills[:5])
        skills_para = (
            f"The role’s focus on {selected_skills} aligns well with my technical background, "
            "and I am comfortable applying these skills in practical, project-based environments."
        )
    else:
        skills_para = (
            "I bring a strong technical foundation and the ability to quickly learn and apply "
            "new tools and technologies as required."
        )

    # -------------------------
    # Motivation paragraph
    # -------------------------
    motivation_para = (
        "I am particularly interested in roles where I can continue learning, take ownership "
        "of meaningful problems, and contribute to building reliable and impactful systems."
    )

    # -------------------------
    # Final letter
    # -------------------------
    return f"""
Dear Hiring Manager,

I am writing to apply for the {job_title} position.

{exp_line}

{role_para}

{skills_para}

{motivation_para}

Thank you for your time and consideration.

Sincerely,
{name}
""".strip()
