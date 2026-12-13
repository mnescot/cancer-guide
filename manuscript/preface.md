## Preface
Consider a question about the fictional hospital at the center of this book. If the hospital already knows whom to call, why would it need a model? It takes most of a semester to give a satisfying answer. We have to understand what the hospital knows, what it has recorded, what it could change and what it owes people who will never appear in the training set.

A developer might start with the latency of the records service. A statistician might ask which outcomes would have occurred without outreach. A clinician might wonder which caller speaks the patient's language. Each has found a condition under which the entire project could fail. Too often their answers end up in separate documents, reviewed at different times by people with different authority to act.

This book puts them in the same argument. Its central claim is that the meaning of an AI result depends on the process that produced its evidence and the decision that will consume it. A numerical example earns its place here when it changes what we would measure, build or conclude.

That principle explains why a book about AI spends time on a withdrawn laboratory result, an ambiguous tissue specimen and a hospital that stops transmitting records. A larger model might represent each of those cases more fluently and still make the same mistake. We will need statistical models to recognize patterns, clinical knowledge to interpret them and engineering discipline to preserve those interpretations through change.

The recurring case is deliberately ordinary. Twelve people leave hospital and a team has time for three reviews. By the end of the book you will have a working model, a credible alternative policy and some uncomfortable evidence about the people both policies miss. You should also be able to explain why a prospective study remains necessary.

## Working across disciplines
The course assumes comfort with conditional probability, basic linear algebra, introductory regression and reading Python. You should be able to interpret a confidence interval, multiply a matrix by a vector and explain why a test set must remain independent. The introduction revisits these skills in context. If one is unfamiliar, work through the numerical examples with a partner before attempting the notebooks.

For clinical readers, follow a single observation through each calculation. Identify the person it belongs to, the unit, the time and what a missing value would mean. For engineering readers, ask a colleague to describe one exception to the clean workflow you infer from the schema. For research readers, decide which part of the variation would persist if you collected the specimens again at a different center.

The chapters alternate between analysis and implementation. Work the calculation on paper, predict the direction of the result, then run the lab. A discrepancy is useful. Write down whether it arose from your assumptions, the implementation or a different definition of the target. Each chapter closes with a more demanding problem, a solution to compare with your own and a question for further investigation.

The institutional map describes areas of study inspired by eight centers. The cases and numerical demonstrations are constructed for teaching. No case represents an actual patient's experience or a center's practice. All named tools and research examples require their own assessment of evidence, intended use and terms.

This AI-generated textbook has not received independent clinical peer review. It supplies no clinical protocol or individual medical advice. Keep real records out of the notebooks. Any use in human research or patient care requires appropriate institutional, clinical, statistical, privacy, regulatory and security review. Read current primary sources before relying on a technical or regulatory detail.

## How to audit a claim
“More events were found” sounds like a result. It could describe more complete record linkage, a change in the people reviewed or an increase in illness. In this revision each chapter includes an additional investigation of a choice like this. Follow one example from its input records through the calculation to the narrowest conclusion the evidence supports.

The bibliography separates the reading from the evidence inspected for this revision. Select a title to open the reading. Select the status beside its number to open the evidence record, which identifies the material examined and the outstanding checks.

### Reading the status labels
Paper indicates that the relevant method was checked in the original paper. Technical identifies a specification, API model, manual or released code. It supports a particular technical detail, sometimes at a different version from the general reading. Author identifies a research group's own project record or abstract. Related indicates a supporting source such as another implementation. Pending marks a reading still awaiting direct review.

The original papers inspected were the contrastive learning and federated averaging studies. Many clinical publications, reporting standards and regulatory documents could not be checked directly. Their entries are leads for further reading. Confirm the original text, version, scope and updates before relying on them.

For the journal club, bring one claim, the passage you believe supports it and a statement of what that passage leaves uncertain. A well-documented disagreement is a useful research result.
