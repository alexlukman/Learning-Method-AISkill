# Research Evidence

Research cutoff: 2026-11-19 (the date this repository was built).

## How to read this file

Evidence levels used across the repository:

- **Level A, direct:** the subject and the intervention were studied together.
- **Level B, strong transferable:** closely related subject or university setting.
- **Level C, general learning science:** established cognitive or educational research, not specific to the subject.
- **Level D, design hypothesis:** a reasonable implementation that has not been adequately tested. Never present Level D as established.

Verification status: items marked **[verified]** had their title, authors, year and key claim confirmed in a web search during construction. Items marked **[not re-verified]** are cited from the builder's background knowledge and should be checked before anyone relies on them. No effect size here comes from a source that was not seen.

There is **no verified controlled study of this skill suite on any specific LLM agent** (Claude, Gemini, GPT/Codex, or open-weight models) in this record. Evidence about "AI tutors" comes from GPT-family tools and one custom tutor. It is Level B or C for this skill.

## 1. Study records

### 1.1 Practice testing and spacing

**Dunlosky, Rawson, Marsh, Nathan, Willingham (2013).** Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest* 14(1), 4-58. DOI 10.1177/1529100612453266. [verified]
- Population/discipline: review of lab and classroom studies, many age groups and subjects.
- Method: monograph review of 10 techniques, rated by generalizability across conditions, learners, materials and tasks.
- Intervention/comparison: techniques versus common study habits.
- Findings: practice testing and distributed practice rated high utility; interleaved practice, elaborative interrogation and self-explanation rated moderate; summarization, highlighting, keyword mnemonic, imagery for text and rereading rated low.
- Limitations: many included studies are lab studies with short retention intervals and non-STEM materials; "low utility" does not mean zero effect. Level C.

**Rowland (2014).** The effect of testing versus restudy on retention: a meta-analytic review of the testing effect. *Psychological Bulletin* 140(6), 1432-1463. DOI 10.1037/a0037559. [verified]
- Method: meta-analysis, 159 effect sizes (as reported in secondary summaries), testing versus restudy.
- Findings: overall effect about g = 0.50. Secondary summaries report larger effects with feedback (about g = 0.73) than without (about g = 0.39); treat those two numbers as [not re-verified].
- Limitations: mostly lab memory tasks; question format and retrievability moderate the effect. Level C.

**Cepeda, Pashler, Vul, Wixted, Rohrer (2006).** Distributed practice in verbal recall tasks: a review and quantitative synthesis. *Psychological Bulletin* 132(3), 354-380. DOI 10.1037/0033-2909.132.3.354. [verified]
- Method: meta-analysis, 839 assessments of distributed practice in 317 experiments from 184 articles.
- Findings: the inter-study gap that maximizes retention increases with the retention interval. No single gap is best for everyone.
- Limitations: verbal recall tasks, not problem solving. Level C. This is why the review schedule in `spaced-review.md` is Level D.

### 1.2 Active learning in STEM

**Freeman et al. (2014).** Active learning increases student performance in science, engineering, and mathematics. *PNAS* 111(23), 8410-8415. DOI 10.1073/pnas.1319030111. [verified]
- Population: 225 studies of undergraduate STEM courses; discipline: all STEM.
- Method: meta-analysis, active learning versus traditional lecture.
- Findings: exam and concept-inventory performance rose by about 0.47 SD under active learning (158 studies); the odds ratio for failing was about 1.95 under lecture (67 studies); gains held across STEM disciplines and were larger on concept inventories than on exams.
- Limitations: "active learning" covers very different practices; many studies were quasi-experimental. Level B for all STEM coaches here.

**Hake (1998).** Interactive-engagement versus traditional methods: a six-thousand-student survey of mechanics test data for introductory physics courses. *American Journal of Physics* 66(1), 64-74. DOI 10.1119/1.18809. [verified]
- Population: 62 introductory physics courses, N = 6542, high school to university.
- Method: pre/post Force Concept Inventory or Mechanics Diagnostic, average normalized gain.
- Findings: traditional courses averaged a normalized gain of about 0.23; courses using interactive engagement achieved substantially higher gains.
- Limitations: course-level, non-randomized, instructors self-selected. Level A for physics coaching as a general method, not for AI tutoring.

### 1.3 Interleaving, worked examples, self-explanation

**Rohrer, Dedrick, Hartwig, Cheung (2020).** A randomized controlled trial of interleaved mathematics practice. *Journal of Educational Psychology* 112(1), 40-52. DOI 10.1037/edu0000367. [verified]
- Population: 54 grade 7 classes, 787 students, 15 teachers, five schools; discipline: mathematics.
- Method: cluster RCT over four months; interleaved versus blocked assignments, then a delayed test.
- Findings: the interleaved group scored far higher on the delayed test (roughly 62 percent versus 38 percent in summaries of the IES review).
- Limitations: school students, author-developed test, took more practice time; a larger replication is funded but its results were not seen. Level B for math and calculus coaches, Level C for other subjects.

**Renkl, Atkinson, Maier, Staley (2002).** From example study to problem solving: smooth transitions help learning. *Journal of Experimental Education* 70(4), 293-315. [verified title and journal]
- Method: experiments on fading worked-out solution steps in school and university-level physics and electricity content.
- Findings: fading improved performance on near-transfer problems and reduced errors compared with example-problem pairs.
- Limitations: modest samples; benefits strongest for near transfer. Level C/B.

**Kalyuga, Ayres, Chandler, Sweller (2003).** The expertise reversal effect. *Educational Psychologist*. [verified in part: authors, journal and finding; volume, pages and DOI not re-verified]
- Finding: instructional techniques effective for novices lose effectiveness, or reverse, as learners gain expertise (for example worked examples versus problem solving).
- Limitations: many demonstrations use subjective cognitive-load ratings; some effects appear outside the cognitive-load framework. Level C. This is the basis for fading scaffolds by performance.

**Bisra, Liu, Nesbit, Salimi, Winne (2018).** Inducing self-explanation: a meta-analysis. *Educational Psychology Review*. [verified in part: authors, journal and finding; volume, pages and DOI not re-verified]
- Method: meta-analysis of 64 studies, nearly 6000 participants, prompted self-explanation versus other conditions.
- Findings: prompted self-explanation has a moderate positive effect on learning outcomes; learners benefit more from generating explanations than from only receiving them.
- Limitations: prompt type and domain matter; scripted prompts dominate. Level C.

### 1.4 What not to use

**Pashler, McDaniel, Rohrer, Bjork (2008).** Learning styles: concepts and evidence. *Psychological Science in the Public Interest* 9(3), 105-119. DOI 10.1111/j.1539-6053.2009.01038.x. [verified]
- Finding: no adequate evidence supports matching instruction to learning styles. This is why the coach never sorts students into visual, auditory or kinesthetic types. Multiple representations are used because the **content** needs them, not because of a learner type.

### 1.5 Generative AI and learning

**Bastani, Bastani, Sungu, Ge, Kabakci, Mariman (2025).** Generative AI without guardrails can harm learning: evidence from high school mathematics. *PNAS* 122(26), e2422633122. DOI 10.1073/pnas.2422633122. [verified]
- Population: nearly 1000 high school math students in Turkey; discipline: math.
- Method: field experiment with three conditions: standard GPT-4 interface (GPT Base), GPT-4 with learning-safeguarding prompts (GPT Tutor), and a control without AI.
- Findings: practice with GPT Base improved practice performance, but when access was removed students did worse than those who never had access (a 17 percent reduction reported for GPT Base). The safeguards in GPT Tutor largely mitigated this harm. Students used GPT Base as a crutch.
- Limitations: high school, one country, one course unit, GPT-4. Level B. This is the main support for the anti-dependency rules.

**Kestin, Miller, Klales, Milbourne, Ponti (2025).** AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports* 15, 17458. DOI 10.1038/s41598-025-97652-6. [verified]
- Population: Harvard undergraduates in an introductory physical sciences course; discipline: physics.
- Method: crossover design. Each student learned one topic through an in-class active learning lesson and another through a custom AI tutor at home, in consecutive weeks; pre-test and post-test.
- Findings: students learned significantly more in less time with the AI tutor (summaries report a median of about 49 versus 75 minutes) and reported more engagement and motivation. The tutor was built on the same pedagogical principles as the lessons.
- Limitations: one course, two short lessons, short-term post-test. An independent blog re-analysis (not peer reviewed) argues that the headline "more than double" depends on how the baseline is computed and is smaller when each student's own pre-test is used. Retention and independent performance beyond the post-test were not established in what was seen. Level A for physics AI tutoring with a purpose-built design, Level B elsewhere. The tutor was **designed** to scaffold, not to give answers.

**Fan, Tang, Le, Shen, Tan, Zhao, Shen, Li, Gasevic (2025; first posted 2024).** Beware of metacognitive laziness: effects of generative AI on learning motivation, processes, and performance. *British Journal of Educational Technology* 56(2), 489-530; preprint arXiv 2412.09315. [verified]
- Population: 117 university students; task: writing.
- Method: randomized comparison of ChatGPT, a human expert, a writing-analytics tool and no extra support.
- Findings: the ChatGPT group improved essay scores more, but knowledge gain and transfer were not significantly different, and the authors report signs of dependence and reduced metacognitive processing.
- Limitations: writing task, short study. Level B. It supports separating performance with AI from independent learning.

**Lehmann, Cornelius, Sting (2025).** AI meets the classroom: when do large language models harm learning? arXiv 2409.09047 (v2, March 2025). [verified, preprint]
- Population: university programming courses (observational data) plus two pre-registered laboratory experiments.
- Findings: no overall effect of LLMs on learning outcomes in the experiments. Effect depends on usage: students who substitute LLM-generated solutions for their own work cover more topics but understand each less; students who use LLMs to complement learning (explanations) understand more. The abstract of v2 reports that LLMs widen the gap between low and high prior knowledge; an earlier version stated that students without prior knowledge gain more, so this point is **unsettled**.
- Limitations: preprint, programming context. Level B for the programming coach and Level C elsewhere.

### 1.5a Excluded evidence

**Wang and Fan (2025).** The effect of ChatGPT on students' learning performance, learning perception, and higher-order thinking: insights from a meta-analysis. *Humanities and Social Sciences Communications* 12, 621. **Retracted** (April 22, 2026, per press reports; notice cited "discrepancies in the meta-analysis"). The large positive effect it reported (g = 0.867) must **not** be used to claim that ChatGPT improves learning. It is listed here only so nobody cites it by accident.

## 2. Evidence about measurement

- **Calculus Concept Inventory.** Epstein (2013), *Notices of the AMS* 60(8), 1018, built a concept test modeled on the Force Concept Inventory. Gleason et al. (2019), *International Journal of Mathematical Education in Science and Technology* 50(6), 825, published a psychometric analysis and the field notes limited validity work. A funded effort to build a revised inventory exists. Consequence: this repository uses conceptual questions but does not claim a validated calculus concept score. [verified from listings]
- **Concept inventories generally** (Force Concept Inventory, Hestenes, Wells, Swackhamer 1992, *The Physics Teacher* 30, 141 [not re-verified]; DIRECT circuits test, Engelhardt and Beichner 2004, *American Journal of Physics* 72(1), 98-115, DOI 10.1119/1.1614813 [verified]; CAOS for statistics, delMas, Garfield, Ooms, Chance 2007, *Statistics Education Research Journal* 6(2) [verified]) are used as sources of misconception patterns, not as scoring tools.

## 3. From evidence to design (decision table)

| Design decision | Evidence | Level |
|---|---|---|
| Retrieval at the start of sessions, no notes | Rowland 2014; Dunlosky 2013 | C |
| Feedback after retrieval | Rowland 2014 (feedback moderator) | C |
| Spaced review driven by performance | Cepeda 2006 | C for spacing, D for the actual intervals |
| Interleaved mixed practice once procedures are secure | Rohrer 2020; Dunlosky 2013 (moderate) | B for math, C elsewhere |
| Worked examples, then fading | Renkl 2002; Kalyuga 2003 | C/B |
| Remove scaffolds as expertise grows | Kalyuga 2003 | C |
| Self-explanation prompts | Bisra 2018 | C |
| Active, student-attempts-first teaching | Freeman 2014; Hake 1998 | B (A for physics) |
| Hint ladder, no answer dumps, twin problems | Bastani 2025; Kestin 2025 (tutor designed to scaffold); Lehmann 2025; Fan 2025 | B |
| Separate AI-assisted from independent performance | Bastani 2025; Fan 2025 | B |
| Specific numbers: hint thresholds, 60-80% success target, 2-of-3 mastery rule, review gaps | None directly | **D** |
| No learning styles | Pashler 2008 | C |

## 4. Gaps and contradictions

- No verified controlled study of this skill suite across AI agents as a tutor. No verified study for calculus, linear algebra, chemistry, mechanical, electrical or biomedical engineering with AI tutors at university level.
- Kestin 2025 is positive for a designed tutor; Bastani 2025 and Fan 2025 show harm or no learning gain for unguided use. The honest summary is that **design and usage determine the outcome**.
- Lehmann 2025 found no overall effect, and its prior-knowledge finding changed between versions.
- Many techniques have strong lab evidence but little field evidence at university level for each specific discipline.
- Effect sizes from different interventions are not directly comparable: tests, retention intervals and populations differ. Do not rank techniques by effect size alone.
- Subject-specific evidence is summarized in each subject coach's `subject-pedagogy.md` with the same level labels.

## 5. Bibliography summary

Bastani et al. 2025 (PNAS). Bisra et al. 2018. Cepeda et al. 2006. Dunlosky et al. 2013. Engelhardt and Beichner 2004. Epstein 2013. Fan et al. 2025. Freeman et al. 2014. Gleason et al. 2019. Hake 1998. Kalyuga et al. 2003. Kestin et al. 2025. Lehmann et al. 2025. Pashler et al. 2008. Renkl et al. 2002. Rohrer et al. 2020. Rowland 2014. delMas et al. 2007. Wang and Fan 2025 (retracted, excluded).
