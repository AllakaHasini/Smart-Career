def generate_timeline(row):
    if row["level"] == "Beginner":
        return "Short-term: start immediately"
    elif row["level"] == "Intermediate":
        return "Mid-term: after you learn basics"
    else:
        return "Long-term: complete 1–2 prereq courses first"
