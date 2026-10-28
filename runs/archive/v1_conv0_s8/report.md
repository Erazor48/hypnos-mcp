# LoCoMo conversation 0, sessions 1-8

## Nights

8 nights: 80 cards written, 78 kept, 2 rejected by the grounding rule (2%). Writing: median 9 s and 220 output tokens per night.

## F1 (x100) per run

| Condition | run 0 | run 1 | run 2 | mean ± sd over runs |
|---|---|---|---|---|
| alone | 7.2 | 2.4 | 5.4 | **5.0 ± 2.4** |
| hypnos | 31.3 | 34.9 | 36.5 | **34.2 ± 2.6** |

66 questions, 3 runs per condition, sd = sample standard deviation of the run means.

## Hypnos minus the model alone

Paired over 66 questions (F1 averaged over the runs of each question first): **+29.2 F1, 95 % bootstrap interval +21.6 to +37.1** (10,000 resamples of the questions).

| Category | Questions | Alone | Hypnos |
|---|---|---|---|
| multi-hop | 10 | 3.1 | 25.0 |
| temporal | 18 | 2.0 | 42.7 |
| open-domain | 4 | 7.4 | 13.7 |
| single-hop | 34 | 6.9 | 34.9 |

## Cost and behaviour

| | Alone | Hypnos |
|---|---|---|
| Median prompt tokens per question (all model calls) | 65 | 1014 |
| Median seconds per question | 0.5 | 3.7 |
| Recall calls per question (mean) | - | 1.01 |
| Answers without recall, dropped by the rule | - | 0 of 198 |
| Memory read per recall (median, ~4 characters per token) | - | ~108 tokens |

## The whole history in the prompt instead

6 questions, one call each: median 6173 prompt tokens, 3 s, F1 68.1 (Hypnos on the same questions: 1024 prompt tokens, F1 28.4 over its runs).

## Questions Hypnos missed in every run

13 questions. First ones, with the trace of run 0:

- q1 (temporal) When did Melanie paint a sunrise? truth: *2022*, answer: *Melanie painted the lake sunrise in May 2023.*, recall queries: ['Melanie paint sunrise']
- q4 (multi-hop) What is Caroline's identity? truth: *Transgender woman*, answer: *I do not know her identity.*, recall queries: ['Caroline identity']
- q11 (multi-hop) Where did Caroline move from 4 years ago? truth: *Sweden*, answer: *Caroline moved from her home country in May 2019.*, recall queries: ['Caroline moved 4 years ago']
- q12 (temporal) How long ago was Caroline's 18th birthday? truth: *10 years ago*, answer: *I do not know when Caroline's 18th birthday was.*, recall queries: ['Caroline birthday 18']
- q19 (multi-hop) What do Melanie's kids like? truth: *dinosaurs, nature*, answer: *Melanie's kids enjoy painting nature-inspired art, swimming, and attending piano lessons.*, recall queries: ["Melanie's kids interests likes toys activities"]
- q24 (multi-hop) What does Melanie do to destress? truth: *Running, pottery*, answer: *Melanie uses painting to express feelings and relax.*, recall queries: ['Melanie destress relaxation activities']
- q82 (single-hop) What did the charity race raise awareness for? truth: *mental health*, answer: *The memory does not mention what the charity race raised awareness for.*, recall queries: ['charity race awareness cause']
- q83 (single-hop) What did Melanie realize after the charity race? truth: *self-care is important*, answer: *I do not know.*, recall queries: ['Melanie charity race realization']
