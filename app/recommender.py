import os
import math


BASE_DIR = os.path.dirname(os.path.dirname(__file__))


# ------------------------------
# SIMPLE TEXT EMBEDDING FUNCTION
# ------------------------------
def embed(text):
    """
    Converts text into a simple bag-of-words vector (dictionary form).
    No external libraries needed.
    """
    words = text.lower().split()
    vector = {}

    for w in words:
        vector[w] = vector.get(w, 0) + 1

    return vector


# ------------------------------
# COSINE SIMILARITY WITHOUT LIBS
# ------------------------------
def cosine_similarity(vec1, vec2):
    common = set(vec1.keys()) & set(vec2.keys())

    dot = sum(vec1[w] * vec2[w] for w in common)
    mag1 = math.sqrt(sum(v * v for v in vec1.values()))
    mag2 = math.sqrt(sum(v * v for v in vec2.values()))

    if mag1 == 0 or mag2 == 0:
        return 0.0

    return dot / (mag1 * mag2)


# ------------------------------
# LOAD COURSES FROM CSV
# ------------------------------
def load_locations(csv_file):
    locations = []

    # Read CSV manually (no pandas)
    with open(csv_file, 'r', encoding='utf-8') as file:
        lines = file.read().splitlines()

    header = True
    for line in lines:
        if header:
            header = False
            continue

        parts = line.split(',')
        if len(parts) < 2:
            continue

        name = parts[0].strip()
        desc = ",".join(parts[1:]).strip()

        locations.append({
            "name": name,
            "desc": desc,
            "embedding": embed(desc)
        })

    return locations


# ------------------------------
# RECOMMENDER FUNCTION
# ------------------------------
def recommend_places(query, locations, top_n=5):
    query_vec = embed(query)
    scored = []

    for item in locations:
        similarity = cosine_similarity(query_vec, item["embedding"])
        scored.append((item["name"], item["desc"], similarity))

    scored.sort(key=lambda x: x[2], reverse=True)
    return scored[:top_n]


# ------------------------------
# MAIN RUN
# ------------------------------
if __name__ == "__main__":
    csv_path = os.path.join(BASE_DIR, "data", "courses.csv")

    print("Loading data from:", csv_path)

    locations = load_locations(csv_path)

    print("\nCourse Recommender Ready!\n")

    query = input("Search for a course: ")

    results = recommend_places(query, locations)

    print("\nTop Recommendations:\n")
    for name, desc, score in results:
        print(f"📌 {name}   (score: {score:.4f})")
        print(f"   → {desc}\n")
