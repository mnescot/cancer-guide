# Introduction

This introduction does three things. It tells one short story that contains most of the difficulties this book addresses. It introduces the fictional hospital and the running problem to which many chapters return. And it gives a map of the book, with suggested routes for readers of different backgrounds. It uses a few technical terms before they are properly defined; each is explained in Chapter 1 or Chapter 2, and nothing here needs to be mastered before reading on.

## A Monday morning

On a Monday morning a woman returns to her local community hospital, unwell, ten days after an operation for colorectal cancer at a regional cancer center two hours' drive away. She had telephoned the cancer center on Saturday to say that she felt feverish. The nurse who took the call wrote a note, and the note will be filed in the center's record system on Tuesday. The visit to the community hospital will reach the cancer center's records only at the end of the month, when the two institutions exchange data.

Six months later an analyst at the cancer center assembles a dataset to train a model that predicts which patients will need unplanned hospital care after discharge. In that dataset, the Saturday telephone call sits neatly before the Monday visit. A model trained on it discovers that a weekend call is an excellent predictor of a hospital visit, and its measured performance is very good.

Now return to that Monday, and imagine the model in use. At eight o'clock, when it produces its list of patients at risk, the Saturday note has not yet been filed. The model cannot see the very signal on which its reported performance depended. By the time the note appears on Tuesday, the patient is already in a hospital bed, and an alert would be worse than useless. And if the community hospital had not taken part in the data exchange at all, the visit would never have been recorded: this patient would have entered the training data as someone who did well.

Nothing in this story involves a faulty algorithm. Every record is accurate. What went wrong is that the dataset described what was *eventually known*, and the model had to work with what was *known at the time*. The difference between those two is one of the recurring subjects of this book, and Chapter 4 is devoted to it.

## Three questions in one story

The story also contains three distinct problems that are easily confused, because they use the same data.

The first is to **reconstruct** what happened. Did this patient have an unplanned visit? The cancer center's records are incomplete: care delivered elsewhere arrives late or never. Filling in the picture is a problem of measurement and record linkage. A method for it can be tested by hiding records whose contents are known and seeing whether it recovers them.

The second is to **predict** what will happen. Given what is known at eight o'clock on Monday, which patients are likely to need unplanned care this week? This is a forecasting problem. A method for it can be tested only against snapshots of the data as they stood on past mornings, before the future had unfolded.

The third is to **intervene**. If a nurse telephones a patient this morning, will that prevent the visit? This is a question about the effect of an action. It cannot be answered by any amount of accurate prediction, because it asks about something the historical data do not contain: what would have happened to the same patients had they been treated differently. Answering it requires a comparison, ideally one in which chance decides who receives the call.

The three problems need different evidence, and a project can succeed at one and fail at another. A model may predict visits well and yet identify patients whose visits no telephone call could have prevented. A study may fail to show that calls help and still reveal that a third of outside visits were never being recorded, which is worth knowing in itself. Much of the craft taught in this book consists of keeping these questions apart, deciding which one is being asked, and collecting the kind of evidence that can answer it. Chapter 2 gives the distinction a formal footing, and Chapter 3 turns it into a procedure for framing a project.

## Wexcombe Cancer Center and the morning calls

To keep the discussion concrete, many chapters return to one invented institution and one modest service. **Wexcombe Cancer Center** does not exist. It is a mid-sized regional center with an inpatient oncology service, outpatient clinics, and affiliations with community hospitals across a wide rural area. Its problems are typical ones.

Each morning at 08:00, a nurse-led team at Wexcombe reviews the list of patients who were discharged from the oncology service during the previous twenty-four hours. On a typical day there are about a dozen. The team has time to telephone only a few of them, three on a short-staffed day, to ask about symptoms, check that medications are being taken, and arrange help where needed. The hope is that a timely call will catch a developing problem and prevent an **unplanned acute-care visit**, meaning an emergency department attendance or hospital admission, in the seven days after discharge.

At present the nurses choose whom to call by judgment. The center's leadership asks a question that sounds simple: *could a model help the team choose better?*

Consider what a responsible answer requires.

- We need to say exactly what is to be predicted, for whom, at what moment, and from what information (Chapter 3).
- We need to assemble historical data as they stood at 08:00 on each past morning, and not as they were later corrected and completed (Chapter 4).
- We need a model, a simpler rule to compare it with, and a way of testing both that does not flatter them (Chapters 2 and 5).
- We need to know how many of the patients who had visits were on the list of three, and whether the predicted probabilities can be believed (Chapter 6), bearing in mind that patients are followed for different lengths of time and that some die (Chapter 7).
- We need to ask whose visits go unrecorded because they happen at distant hospitals, and whether the model therefore directs calls away from the patients the center knows least about (Chapters 2 and 21).
- We need to ask whether the nurses, shown the model's list, would act differently, and how the list should be displayed (Chapters 17 and 22).
- We need the list to be produced reliably every night, on infrastructure that protects patient data, and never to be published half-updated (Chapters 23 to 25).
- We need to notice when the model stops working, and to have someone with the authority to turn it off (Chapter 27).
- And at the end we need to know whether patients who are called actually do better, which only a comparative study can show (Chapters 3, 20 and 28).

Chapter 28 builds the whole service on simulated data, and it ends, deliberately, not with a deployed model but with a decision memo that proposes a prospective study. Arriving at that conclusion for good reasons is what the preceding twenty-seven chapters prepare you to do.

The morning call service is a small problem, and it was chosen for that reason. Its smallness lets us follow every consequence of a design choice. Most chapters, however, are about quite different applications, such as reading a mammogram, interpreting a tumor's genome, segmenting an organ for radiotherapy or screening a library of molecules, and each has its own central example. The same questions recur in all of them. Who or what is the unit being predicted? What was known, and when? What process produced the labels? Against what is the model being compared? What action follows, and what is the evidence that the action helps?

## Five ideas that run through the book

It may help to have the book's main arguments stated in advance. Each will be developed with care later; for now they are signposts.

**The record is not the patient.** Clinical data are a by-product of care. What is recorded depends on who was tested, by which instrument, at which hospital, and on whether they came back. A model learns these processes along with the biology. Chapter 1 shows this with cancer staging; Chapter 2 gives the general argument.

**Time has more than one clock.** An event has a time at which it happened and a time at which a given system came to know of it. A model can be trusted in use only if it was trained and tested on what was known at the moment of prediction. Chapter 4 makes this precise.

**The unit of analysis decides what counts as evidence.** Ten thousand image patches from fifty patients are fifty independent observations, not ten thousand. Splitting data, estimating uncertainty and comparing models all depend on identifying the independent unit correctly. Chapter 5 introduces the principle, and Chapters 8 to 12 apply it to cells, slides and scans.

**Prediction is not intervention.** Knowing who is at risk is different from knowing whom an action will help. Many clinical AI projects are prediction projects presented as though they answered an intervention question. Chapters 2, 3 and 20 develop the distinction.

**A model is part of a service.** A prediction has value only through what people do with it, within the capacity they have, using systems that must keep working. Evaluation therefore extends beyond the model to the workflow, the display, the infrastructure and the governance around it. Parts VI and VII are about this.

## A map of the book

**Part I: Foundations.** Chapter 1 introduces cancer for computational readers: its biology, how it is diagnosed, staged and treated, the path a patient follows, and the kinds of data produced along the way. Chapter 2 introduces machine learning for clinical readers, from logistic regression to foundation models, and ends with the observation process and the three kinds of question. Chapter 3 shows how to frame a clinical question as a specification that can be built and evaluated. Chapter 4 covers clinical data, the standards used to exchange them, and the handling of time. Chapter 5 surveys the software frameworks and libraries used throughout the book and the validation methods (grouped and temporal splits, nested cross-validation, the bootstrap) on which honest evaluation rests.

**Part II: Risk, Screening and Time.** Chapter 6 treats screening and early detection, where the condition sought is rare and most positive results are false alarms. Chapter 7 treats survival analysis, where patients are followed for different lengths of time and may experience competing events.

**Part III: Molecular and Imaging Data.** Chapter 8 covers cancer genomics, from sequencing to the interpretation of variants. Chapter 9 covers single-cell and spatial measurements. Chapter 10 covers the integration of several molecular data types. Chapter 11 covers radiology and Chapter 12 computational pathology. Each begins with how the measurement is made, because that determines which analyses are valid.

**Part IV: Language and Multimodal Models.** Chapter 13 covers large language models applied to clinical text, including retrieval, grounding, extraction and agents. Chapter 14 covers models that learn from images and text together.

**Part V: Therapeutic Discovery and Development.** Chapter 15 covers machine learning in drug discovery. Chapter 16 covers drug development and the surveillance of safety after approval.

**Part VI: AI in Clinical Practice.** Chapter 17 covers precision oncology and clinical decision support. Chapter 18 covers surgery and radiation oncology. Chapter 19 covers blood cancers and cellular therapy. Chapter 20 covers clinical trials and methods for causal inference. Chapter 21 covers survivorship, supportive care and patient-reported outcomes. Chapter 22 covers visualization, the surface through which clinicians meet every model in the book.

**Part VII: Cloud Platforms, Privacy and Operations.** Chapters 23, 24 and 25 implement one workload on Amazon Web Services, Microsoft Azure and Google Cloud, each chapter emphasizing a different aspect of running clinical AI in the cloud. Chapter 26 covers privacy and learning across institutions without pooling data. Chapter 27 covers monitoring, operations and governance.

**Part VIII: Capstone.** Chapter 28 builds the Wexcombe morning call service from question to decision memo.

**Part IX: Working with an AI Research Workbench.** Chapter 29 revisits the whole book from the position of a scientist directing an AI agent, using Claude Science as the example. It sets out what data may enter such a tool, how to specify an analysis, and why checking that a report matches what was run is different from checking that the right thing was run. Chapter 30 follows a related question through Codex and the Life Science Research plugin. It shows how a result can change when a search stops too early or two articles describe one trial.

## Routes through the book

Everyone should read Part I. Clinicians may skim Chapter 1, and experienced machine learning practitioners may skim the first eight sections of Chapter 2, though both chapters establish terms and examples that later chapters assume. After Part I, the following routes suit particular interests. Chapter 28 is a fitting end to any of them, and the pair of workbench chapters (Chapters 29 and 30) is relevant to every reader who expects to work with AI assistants.

| Reader's interest | Chapters after Part I |
|---|---|
| Clinical prediction and decision support | 6, 7, 13, 17, 20, 21, 22, 27 |
| Genomics and molecular data | 6, 7, 8, 9, 10, 15, 17 |
| Imaging: radiology and pathology | 6, 11, 12, 14, 18, 22 |
| Language models and clinical text | 13, 14, 17, 20, 27 |
| Drug discovery and development | 7, 8, 10, 15, 16, 20 |
| Engineering, platforms and operations | 13, 22, 23, 24, 25, 26, 27 |
| A one-semester survey course | All parts, on the schedule in Appendix C |

## How to study from this book

The book rewards active reading. Three habits will help.

*Work the examples by hand.* The worked examples use small numbers so that every step can be checked with a calculator. Cover the solution, attempt the calculation, and compare. A formula that you have computed once is far easier to recognize in code.

*Predict before you run.* Before executing a cell in a lab, write down what you expect: the direction of an effect, the rough size of a number. When the result differs from your prediction, work out whether your reasoning, your assumptions or your reading of the code was at fault. Those moments are where most of the learning happens.

*Change one thing.* Each lab is small enough to modify. Alter a sample size, a threshold or an assumption, and see whether the conclusion survives. Several exercises ask for exactly this.

Readers from different disciplines should, where possible, work together. The questions a clinician asks of a dataset ("who would have been sent for this test?") and those an engineer asks ("what happens if this job runs twice?") are both indispensable, and each tends to be invisible from the other's position. The book is, in the end, an argument that clinical AI is built well only when those questions are asked in the same room.

We begin with the disease itself.
