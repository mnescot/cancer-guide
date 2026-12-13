# Hybrid retrieval: fuse a lexical and a concept ranking by reciprocal rank.
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

passages = {  # one fictional patient; already filtered by access and date
    "p1": "Pathology S24-0193 diagnosis: invasive ductal carcinoma, grade 2.",
    "p2": "Pathology S24-0207 diagnosis: benign fibroadenoma.",
    "p3": "CT impression: new secondary deposit in the liver.",
    "p4": "CT impression: no evidence of metastasis in the lungs.",
    "p5": "Family history: mother had ovarian cancer.",
    "p6": "Plan: start letrozole and restage in three months.",
}
# A reviewed synonym table stands in for a learned embedding model: each
# surface form maps to a concept, and a passage becomes a concept-count vector.
concepts = {"metastasis": "METS", "metastases": "METS", "secondary deposit":
            "METS", "liver": "LIVER", "hepatic": "LIVER", "lungs": "LUNG",
            "carcinoma": "CANCER", "cancer": "CANCER", "pathology": "PATH",
            "diagnosis": "PATH"}
axes = sorted(set(concepts.values()))


def lexical_ranking(question, corpus):
    """Passage ids ordered by TF-IDF cosine similarity; zero scores dropped."""
    vec = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    matrix = vec.fit_transform(corpus.values())
    scores = (matrix @ vec.transform([question]).T).toarray().ravel()
    order = sorted(zip(-scores, corpus))            # ties broken by id
    return [key for s, key in order if s < 0]


def concept_vector(text):
    text = text.lower()
    counts = np.array([sum(text.count(term) for term, concept
                           in concepts.items() if concept == axis)
                       for axis in axes], dtype=float)
    norm = np.linalg.norm(counts)
    return counts / norm if norm else counts


def concept_ranking(question, corpus):
    """Passage ids ordered by cosine similarity of concept vectors."""
    q = concept_vector(question)
    scores = {key: float(concept_vector(t) @ q) for key, t in corpus.items()}
    order = sorted((-s, key) for key, s in scores.items())
    return [key for s, key in order if s < 0]


def rrf_scores(rankings, k=60):
    """Reciprocal rank fusion: sum 1/(k + rank) over lists, ranks from 1."""
    fused = {}
    for ranking in rankings:
        for rank, key in enumerate(ranking, start=1):
            fused[key] = fused.get(key, 0.0) + 1.0 / (k + rank)
    return fused


def rrf(rankings, k=60):
    """Ids by fused score, highest first; ties are broken by id."""
    fused = rrf_scores(rankings, k)
    return sorted(fused, key=lambda key: (-fused[key], key))


questions = ("hepatic metastases", "liver metastasis", "S24-0193 diagnosis")
for question in questions:
    lex = lexical_ranking(question, passages)
    con = concept_ranking(question, passages)
    print(f"{question!r}\n  lexical {lex}\n  concept {con}"
          f"\n  fused   {rrf([lex, con])}")

assert lexical_ranking("hepatic metastases", passages) == []   # no shared word
assert concept_ranking("hepatic metastases", passages)[0] == "p3"
assert "p4" in concept_ranking("hepatic metastases", passages)  # negated!
assert lexical_ranking("S24-0193 diagnosis", passages)[0] == "p1"
assert rrf([["A", "B", "C"], ["C", "A", "D"]]) == ["A", "C", "B", "D"]
# The concept ranking cannot tell two specimen codes apart, so the fused
# scores tie and only the tie-break rule puts the right specimen first.
tie = rrf_scores([["p1", "p2"], ["p2", "p1"]])
assert tie["p1"] == tie["p2"]
