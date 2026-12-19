import json
import re

def read_ad(text):
    """Return [(skill, level), ...], most mentioned skills first."""
    # 1. load both JSON files
    with open("my_skills.json","r", encoding="utf-8") as f1:
        my_skills = json.load(f1)

    with open("skills_to_scan.json", "r", encoding="utf-8") as f2:
        skills_to_scan = json.load(f2)
    # 2. Count how often each skill's words appear in the ad
    skill_counts = {}

    for my_skill in skills_to_scan:
        skill_counts[my_skill] = 0
        for word in skills_to_scan[my_skill]:
            pattern = r"(?<!\w)" + re.escape(word.lower()) + r"(?!\w)"
            skill_counts[my_skill] += len(re.findall(pattern, text.lower()))
    # 3. Keep the skills found, sorted by count
    sorted_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)
    # 4. Look up my level for each one ("gap" if  isn't listed)
    result = []
    for skill, count in sorted_skills:
        if count > 0:
            level = my_skills.get(skill, "gap")
            result.append((skill, level))
    return result