# Retrieve only within the authorized subset using a lexical baseline.
from sklearn.feature_extraction.text import TfidfVectorizer


def search(records, owner, cutoff, question):
    visible = {k: line for k, (who, hour, line) in records.items()
               if who == owner and hour <= cutoff}
    if not visible:
        return []
    vec = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    corpus = vec.fit_transform(visible.values())
    scores = (corpus @ vec.transform([question]).T).toarray().ravel()
    return sorted([(round(float(s), 3), k) for s, k in zip(scores, visible)
                   if s > 0], reverse=True)


print(search(docs, "P", 6, "condition Z"))
assert search(docs, "P", 4, "confirmed") == []
assert search(docs, "P", 6, "evidence")[0][1] == "d2"
