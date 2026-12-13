## Introduction
On Monday morning a woman returns to a community hospital after treatment for colorectal cancer at a referral center. She had called the referral center over the weekend, but the note about that call will arrive on Tuesday. Her visit to the community hospital will appear only after a monthly exchange. A retrospective extract assembled in June puts the call before the visit. To a model trained in June, the call seems an excellent predictor.

Now move the clock back to Monday. The scoring service at the referral center sees neither the call nor the visit. A model can assign a risk on the basis of previous care, yet it cannot know that the event it is trying to predict has already happened. On Tuesday an apparently timely alert would in fact be stale. If the community hospital does not participate in the exchange, the example might enter the training set as a negative.

This one story contains three learning problems. We might try to reconstruct missing clinical information, predict a future event or improve outcomes by changing a service. Their inputs overlap. Their evidence requirements diverge almost immediately.

Reconstruction can be evaluated by withholding known records under a plausible missingness process. Forecasting requires historical snapshots taken before the future unfolds. Evaluating the service requires a comparison of outcomes under alternative actions. Confusing these tasks leads to precise answers to the wrong questions.

The rest of this introduction develops a common notation for moving between the three. It will also explain why the same study can succeed as a prediction exercise, fail as an intervention and still teach the team how to improve its data infrastructure.

## What the learning algorithm sees
Let X denote the features available at a decision time, Y the clinical event of interest and R an indicator that the event would be captured if it occurred. Suppose there are no false reports. The recorded outcome Z is the product YR. For a fixed feature profile x, elementary conditional probability gives

= P(Z=1 | x) = P(Y=1 | x) × P(R=1 | Y=1, x)

Consider two regions with the same 20% true event probability. The center captures 90% of events locally and 50% elsewhere. A learner that predicts 18% for local residents and 10% elsewhere can be perfectly calibrated against recorded data. The apparent geographic gradient is entirely due to observation.

Even unlimited training data would identify only the product without further information. A recorded probability of 10% is compatible with a true risk of 10% and complete capture, or 40% and one-quarter capture. This is an identification problem. Larger samples reduce uncertainty around the product without resolving its factors.

A possible remedy is an independent ascertainment study. Sample residents from each region regardless of their model score and reconcile outcomes with another authorized source. If the new source covers only a particular insurer, the study has introduced a new selection problem. Describe its coverage before extrapolating the result.

The argument also applies to pathology labels conditional on biopsy, drug events conditional on reporting and symptoms conditional on questionnaire return. Throughout the book, ask what had to happen before the learner could see a positive example. Then ask what evidence was needed to assign a negative one.

## Why a loss function matters
Assume for a moment that the recorded endpoint is exactly the one we want. For a given profile let q be its event probability. A model predicts p. Squared error is (1-p) squared for an event and p squared otherwise. Weighting these alternatives by their probabilities and completing the square gives

= q(1-p)² + (1-q)p² = q(1-q) + (p-q)²

The first term remains even for an oracle that knows q. The second is the price paid for forecasting the wrong probability. At q = 0.20 the oracle's average loss is 0.16. A forecast of 0.50 adds 0.09, giving 0.25. A model forecasting zero for everyone would achieve 80% classification accuracy in this example while assigning impossible odds to every event.

A strictly proper scoring rule [SCORE] makes an honest probability optimal in expectation. Logarithmic loss has the same optimum and penalizes an extremely confident mistake severely. For one observed positive, a forecast of 0.01 costs about 4.61 natural log units. A forecast of 0.50 costs about 0.69. This distinction matters when a rare event is assigned very small probabilities.

Neither score by itself describes the value of the action. Suppose only three people can be called. A strictly increasing transformation of the probabilities leaves their ranking unchanged and can make their squared error much worse. Conversely, a modest average improvement can occur entirely among people too far down the list to affect selection. Chapter 4 works through this tension in screening. Chapter 26 measures it in a constrained service.

## From a row to a representation
A specimen may be represented by a vector of measurements, a bag of image patches and several paragraphs. A model makes choices about which distinctions to retain. A mean of tile features discards their locations. A sequence model may retain location while unintentionally encoding the order in which slides were scanned.

For a concrete example let a two-row matrix contain the vectors (2, 0) and (0, 1). A linear score with weights (1, 3) assigns the rows 2 and 3. Averaging the rows before scoring gives 2.5, exactly the average of the scores. This equality follows from distributivity. It fails once the operation includes a nonlinearity.

= max(0, mean(-2, 2)) = 0      mean(max(0, x)) = 1

The second expression uses the same two inputs. If negative and positive patches cancel before the nonlinearity, the aggregate loses a signal that survives when each patch is transformed first. Whether that signal is a rare focus of interest or a staining artifact depends on evidence beyond the matrix.

A neural network learns transformations from data. A foundation model brings transformations learned on an earlier corpus. Pretraining shifts part of the study upstream. We need to know what the upstream model saw and which properties its objective rewards. An image and report alignment task can reward the hospital's formatting conventions just as readily as morphology.

Before adding another modality, ask what ambiguity it could resolve. A missing piece of evidence that would change a decision is a stronger motivation than a gain on an unrelated benchmark. Chapters 6 through 12 trace this question from a specimen to a multimodal model.

## From prediction to an intervention
Let Y(1) be the outcome under an offered review and Y(0) the outcome under the comparison service. An outcome of one denotes an undesirable event. A useful conditional contrast is the expected reduction in events for a group with features x.

= b(x) = E[Y(0) | X=x] - E[Y(1) | X=x]

Only one outcome is observed per episode. Suppose staff tend to call people in greatest distress. If visits occur in 30% of those called and 10% of those left uncalled, the observed difference is compatible with help, harm or no effect. The called group might otherwise have experienced a 50% visit rate. No comparison of model fit can recover that missing number unaided.

Random assignment can make the groups comparable in expectation. Where that design is unavailable, observational identification requires defensible assumptions about assignment, measurements, overlap and the versions of the intervention. A text message with no reply option and a conversation with an interpreter are different versions of outreach. A binary contact flag obscures the distinction.

Scarcity introduces another complication. A call to one person can displace another. The outcome for a person may depend on the assignment of the entire queue. A service-level comparison can capture displaced work and shared staffing effects that an isolated patient comparison leaves out.

We will first evaluate how well a queue covers recorded events. Only after examining measurement, design and feasibility can we return to the question of benefit. This separation is the reason the last chapter ends with a proposed comparative study even though its code runs successfully.

## A semester of investigation
In weeks 1 and 2, use Chapters 1 through 3 to define a question, draw an episode timeline and construct a deliberately misleading validation split. Exchange data contracts with another team. A reader should be able to reconstruct your cohort without asking what you meant by a completed test.

In weeks 3 and 4, study Chapters 4 and 5. Submit a screening calculation and a competing-event analysis. Identify one plausible observation process that could reverse your conclusion. In weeks 5 through 7, work through Chapters 6 through 12 in pairs. Choose two modalities and trace a single source of variation across both. Defend the unit of replication.

Weeks 8 through 10 move from evidence to action. Use Chapters 13 through 19 to critique a published study, formulate an estimand and write a trial or service evaluation protocol. Assign one team member to represent a patient whose records are incomplete. Require a change to the design in response to that perspective.

In weeks 11 and 12, build a review display and design a deployment on one provider using Chapters 20 through 24. Ask a second team to reproduce your result on paper using a different provider. Explain what remains portable. In weeks 13 and 14 use Chapters 25 and 26 to rehearse an incident, run the capstone and defend a decision about further evaluation.

Keep a single research record throughout. Each revision should show the assumption that changed, the evidence behind it and the downstream conclusions affected. The most valuable final submission may be a well-supported decision to stop. The companion repository includes a grading guide for the research record, executable work and oral defense.

## A first reproducibility check
Create a local Python 3.12 environment using the repository instructions. The examples run on a CPU. The first chapter uses only the standard library. From the repository root, run the complete first experiment with the command below. It executes the same sequence as the corresponding notebook.

= python tools/run_chapter.py 1

Read the output as two proposed two-person lists and two expected reductions in events under fictional assumptions. The highest-risk pair is AC, with an expected reduction of 0.03. The largest-benefit pair is BD, with a reduction of 0.17. A discrepancy here calls for checking the input vectors and their order before drawing any substantive conclusion.

In each chapter, distinguish the initial example, the extension that reuses its variables and any additional implementation. The notebooks run from top to bottom. Attempt the graduate problem before scrolling to its solution. For each original investigation, change one assumption, predict what should happen and explain any difference from that prediction.

Numbers in square brackets identify readings. Select one to open its entry in the bibliography, then follow the title to the reading or the status to the review record. The chapter's laboratory page links to its notebook. The subject index points to chapter openings, and the PDF outline exposes individual topics. The following pages offer two other entry points through the material, organized by institutions and by disease services.
