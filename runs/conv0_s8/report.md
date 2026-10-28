# LoCoMo conversation 0, sessions 1-8

## Nights

8 nights: 89 cards written, 84 kept, 5 rejected by the grounding rule (6%). Writing: median 12 s and 242 output tokens per night.

## F1 (x100) per run

| Condition | run 0 | run 1 | run 2 | mean ± sd over runs |
|---|---|---|---|---|
| alone | 7.2 | 2.4 | 5.4 | **5.0 ± 2.4** |
| hypnos | 42.8 | 39.2 | 45.6 | **42.5 ± 3.2** |

66 questions, 3 runs per condition, sd = sample standard deviation of the run means.

## Hypnos minus the model alone

Paired over 66 questions (F1 averaged over the runs of each question first): **+37.5 F1, 95 % bootstrap interval +29.2 to +46.0** (10,000 resamples of the questions).

| Category | Questions | Alone | Hypnos |
|---|---|---|---|
| multi-hop | 10 | 3.1 | 26.4 |
| temporal | 18 | 2.0 | 52.0 |
| open-domain | 4 | 7.4 | 9.8 |
| single-hop | 34 | 6.9 | 46.1 |

## Cost and behaviour

| | Alone | Hypnos |
|---|---|---|
| Median prompt tokens per question (all model calls) | 65 | 1215 |
| Median seconds per question | 0.5 | 4.1 |
| Recall calls per question (mean) | - | 1.09 |
| Answers without recall, dropped by the rule | - | 0 of 198 |
| Memory read per recall (median, ~4 characters per token) | - | ~246 tokens |

## The whole history in the prompt instead

6 questions, one call each: median 6173 prompt tokens, 3 s, F1 68.1 (Hypnos on the same questions: 1284 prompt tokens, F1 30.7 over its runs).

## Questions Hypnos missed in every run

8 questions. First ones, with the trace of run 0:

- q2 (open-domain) What fields would Caroline be likely to pursue in her educaton? truth: *Psychology, counseling certification*, answer: *Humanities and LGBTQ studies.*, recall queries: ['Caroline education fields interests', 'Caroline education fields courses', 'Caroline school subjects interests', 'Caroline education fields subjects']
- q7 (multi-hop) What is Caroline's relationship status? truth: *Single*, answer: *I do not know.*, recall queries: ['Caroline relationship status']
- q11 (multi-hop) Where did Caroline move from 4 years ago? truth: *Sweden*, answer: *From her home country.*, recall queries: ['Caroline moved 4 years ago']
- q14 (open-domain) Would Caroline still want to pursue counseling as a career if she hadn't received support growing up? truth: *Likely no*, answer: *Yes, she'd still want to pursue it because she values helping others with mental health struggles.*, recall queries: ['Caroline counseling career support growing up']
- q21 (temporal) When did Caroline have a picnic? truth: *The week before 6 July 2023*, answer: *I do not have information about when Caroline had a picnic.*, recall queries: ['Caroline picnic date time']
- q85 (single-hop) What are Caroline's plans for the summer? truth: *researching adoption agencies*, answer: *Going camping.*, recall queries: ['Caroline summer plans']
- q94 (single-hop) What is Melanie's hand-painted bowl a reminder of? truth: *art and self-expression*, answer: *It was made by a friend for her 18th birthday.*, recall queries: ['Melanie hand-painted bowl reminder']
- q112 (single-hop) What did Mel and her kids paint in their latest project in July 2023? truth: *a sunset with a palm tree*, answer: *They painted nature-inspired art.*, recall queries: ['Mel kids painting July 2023 project']
