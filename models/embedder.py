import re
from collections import Counter
import math

def tokenize(text):
    text = text.lower()
    words = re.findall(r'\b[a-z0-9]+\b', text)
    return words

def embed(text):
    words = tokenize(text)
    return Counter(words)

def cosine_similarity(counter1, counter2):
    common_words = set(counter1.keys()) & set(counter2.keys())
    numerator = sum(counter1[w] * counter2[w] for w in common_words)

    sum1 = sum(v*v for v in counter1.values())
    sum2 = sum(v*v for v in counter2.values())
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    if denominator == 0:
        return 0.0

    return numerator / denominator
