"""Small Naive Bayes spam classifier."""

import math
from collections import Counter, defaultdict


TRAINING_DATA = [
    ("free win money", "spam"),
    ("free prize now", "spam"),
    ("meeting schedule today", "ham"),
    ("project meeting update", "ham"),
]


def tokenize(text):
    return text.lower().split()


def train_naive_bayes(data):
    class_counts = Counter()
    word_counts = defaultdict(Counter)
    vocabulary = set()

    for text, label in data:
        class_counts[label] += 1
        for word in tokenize(text):
            word_counts[label][word] += 1
            vocabulary.add(word)

    return class_counts, word_counts, vocabulary


def predict(text, model):
    class_counts, word_counts, vocabulary = model
    total_docs = sum(class_counts.values())
    scores = {}

    for label in class_counts:
        log_prob = math.log(class_counts[label] / total_docs)
        total_words = sum(word_counts[label].values())
        for word in tokenize(text):
            count = word_counts[label][word]
            prob = (count + 1) / (total_words + len(vocabulary))
            log_prob += math.log(prob)
        scores[label] = log_prob

    return max(scores, key=scores.get), scores


def bayes_rule(prior, likelihood, evidence):
    return likelihood * prior / evidence


if __name__ == "__main__":
    print("Bayes example P(disease | positive):", bayes_rule(0.01, 0.99, 0.05))
    model = train_naive_bayes(TRAINING_DATA)
    print(predict("free money now", model))
    print(predict("project schedule", model))
