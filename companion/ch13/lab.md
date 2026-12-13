# Lab 13: A citation that passes and misleads

Companion to Chapter 13, *Language Models for Clinical Text*. Synthetic data only. Run the cells in order.

This lab builds the checks that surround a language model in an evidence-bound clinical application. No language model is called: every cell runs offline in a few seconds. The point is that the controls around a model (who may see a document, whether a quotation is real, whether the quotation supports the claim, and how success is counted) are ordinary code that you can write and test before any model is chosen.

## Part 1: Is the quotation real?

Three fictional sentences stand in for a document store. Each entry records the patient it belongs to (`P` or `Q`), the hour at which it was released, and its text. Suppose a model has drafted a claim and cited a character span as evidence. The function `evidence` answers one narrow question: does that span exist, in a document that belongs to this patient and had been released by the time of the request, and does it contain exactly the quoted characters?

Read the three calls at the bottom before running the cell. The first cites another patient's document. The second cites a document released at hour 5 for a request made at hour 4. The third cites the same document at hour 6. Predict each result.

{{ example.py }}

The last line prints `True`. The quotation is genuine, the document belongs to the right person and it was visible at the time. But look at the sentence it comes from: *No evidence of condition Z.* A draft that said "the patient has condition Z" and cited these eleven characters would pass this check and be wrong. Provenance (the quotation exists) and support (the quotation backs the claim) are different properties, and this function verifies only the first.

Two engineering details are worth noticing. The check slices a Python string, so offsets count Unicode code points; a service whose components count bytes or UTF-16 units needs an explicit convention. And in a production system the ownership and time test must run *before* retrieval, as a filter on what can be searched, not afterwards as a check on what came back.

## Part 2: The same words, a different person

Extract the same phrase from the family-history sentence. Which two schema fields would have prevented these two distinct interpretation failures?

{{ explore.py }}

The check passes again, this time for a sentence about a relative. The two fields are *experiencer* (patient or family member) and *assertion* (present, absent or uncertain). Exact character matching sees neither.

## Part 3: Retrieve only what the caller may see

A lexical retriever represents each passage by weighted word counts (TF-IDF) and ranks passages by cosine similarity to the question. The function below first restricts the corpus to the requesting patient and to documents released by the cutoff, and only then builds the index. Rebuilding the index for the visible subset means that even the vocabulary cannot leak the existence of a later note. The token pattern keeps one-character tokens so that the code `Z` is searchable.

{{ recipe_retrieve.py }}

For patient P at hour 6 the query matches both of P's sentences with the same score: lexical similarity cannot tell an affirmation from a negation or a family history. The two assertions confirm that another patient's document is invisible and that a query word present in only one sentence retrieves that sentence.

## Part 4: Hybrid retrieval

Lexical retrieval fails on paraphrase. The next cell adds a second ranking based on concepts, using a small reviewed synonym table as a stand-in for a learned embedding model, and fuses the two rankings by reciprocal rank fusion. Watch three queries: one that shares no word with the right passage, one that shares words with two passages, and one that contains an exact specimen identifier.

{{ recipe_hybrid.py }}

"Hepatic metastases" shares no word with any passage, so the lexical list is empty; the concept ranking finds the liver deposit, and also returns the *negated* lung sentence, because both mention the concept. For the specimen identifier the roles reverse: only the lexical ranking knows that `0193` and `0207` are different. The concept ranking orders the two pathology passages the wrong way round, the fused scores tie, and only the tie-break rule puts the right specimen first. Identifiers should be enforced by filters, not left to ranking.

## Part 5: Does the quotation support the claim?

Now give the checker a chance to fail. A claim is a typed object: a concept, an experiencer and an assertion. The function `judge` reads one sentence with NegEx-style rules and returns one of three labels: supported, contradicted, or not enough evidence.

{{ recipe_claims.py }}

The sentence that passed the quotation check in Part 1 is now labelled *contradicted*, and the family-history sentence *not enough evidence*. The last line is a deliberate failure: "Condition Z was excluded" is labelled *supported* because the cue follows the concept, outside the scope these rules examine. Any support checker, whether rules or a model, needs its own reference labels and its own error rate.

## Part 6: Count with explicit denominators

The final cell scores a whole pipeline. The first half reproduces the cascade of Section 13.8: 200 questions, 180 with an authorized source, 144 retrieved, 126 read correctly. The second half simulates a release threshold on a checker score and puts a patient-level bootstrap interval around the result.

{{ recipe_cascade.py }}

Raising the threshold from 0 to 0.7 lifts the supported fraction among released answers from 0.75 to 0.95, and cuts the fraction released from 1.00 to 0.43. Neither number means much without the other.

## Debrief

Experiencer and assertion distinguish family history and negation; exact character matches alone miss both. A quotation check is necessary, cheap and insufficient. Retrieval, reading, support and release are separate stages with separate denominators, and each can be tested without a language model in the loop.

## Graduate problem

### How much is better retrieval worth?
In the cascade above, retrieval improves from 144 to 162 successful cases. Conditional reading accuracy on the newly retrieved cases is only one-half. Assume performance on previous cases is unchanged. Estimate supported answers across the 200 questions and compare with the result from assuming constant reader accuracy.

{{ attempt }}

### Worked reasoning
Eighteen additional passages yield nine additional supported answers. The total becomes 135, or 67.5%. Extrapolating the old conditional accuracy of 0.875 predicts 141.75 expected successes, or about 70.9%. The additional cases are harder, so improving the first stage changes the distribution seen downstream.

### Language exercise
Write five minimal sentence pairs in which only time, experiencer or negation changes. Define the exact fields that should change and those that should remain fixed. Evaluate a lexical retriever and explain which distinctions require a reader.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
