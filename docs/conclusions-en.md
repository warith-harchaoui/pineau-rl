---
title: "Reinforcement Learning: Did We Listen to Joelle Pineau in 2018?"
subtitle: "A survey revisited. Every flaw she exposed in 2018, measured in the papers of 2018 to 2026 and in our own experiments"
author: "Warith Harchaoui"
date: "24 November 2026"
lang: en-GB
bibliography: refs.bib
link-citations: true
---

# Summary {.unnumbered}

In 2018, the researcher Joelle Pineau gave two talks at the largest conferences in artificial
intelligence. With numbers in hand, she showed why the results of a field then at the height of its
glory were hard to believe. That field was deep reinforcement learning, which teaches a machine to
act by trial and error. We counted sixteen flaws in her talks. Papers came without their code.
Settings stayed secret. Competing methods were tuned less carefully than the method being defended.
Experiments rested on too few runs, of which the best were kept. Comparisons went without a
statistical test. Agents were even evaluated in the very situations used to train them
[@pineau2018iclr; @pineau2018neurips; @henderson2018matters].

This document goes through the whole list, flaw by flaw. Each time it asks the same question: eight
years on, did we listen to her? Two instruments answer. The first is a survey: we reread papers with
Pineau's reading grid, extended by a second grid for the flaws hers left unmeasured. We read 50
papers from 2018 and a first random draw of 50 papers from 2025 and 2026. That first draw holds 14
papers on classical RL (robotics, games, control), too few to detect a change, so we topped it up
to 50. The second instrument gathers experiments: we rerun those of 2018 with the algorithms of
2026, writing the protocol before the first training run.

The first surprise: our reading of 2018 departs from Pineau's figures. It finds 55% of papers giving
all the settings of their method, where Pineau counted 90%. So we judge each flaw with the same
grid on both sides, setting the classical RL of 2026 against our own reading of 2018, with the same
grids and the same readers. Four practices changed. Linking the code went from 31% to 74% of
papers, showing the sensitivity to a setting from 44% to 80%, quantifying the compute from 27% to
58%, reporting an uncertainty from 63% to 88%. Code and compute withstand every cut we tried, sensitivity nearly all. The fourth, uncertainty, is fragile: it no longer passes Holm's correction when the thirteen papers read partly by another model are removed (p = 0.07). Read on 20 papers a year between the two dates, they
climb slowly, with no jump right after the checklist NeurIPS has required since 2019. Other
practices show no detectable change: a statistical test (6% then 12%), baselines
described with all their settings (35% then 29%), evaluation on held-out conditions (33% then 45%),
the version of the benchmarks (23% then 26%). Our experiments sharpen the picture of the most famous flaw. Among our thirty runs, two
groups of five drawn at random fool a statistical test in only 1.2% of cases. The test gets fooled
when the runs are sorted (31%). Keeping the best runs inflates the score by 33%. The experiments
also show why a result that looks too good deserves a check: our own baseline collapsed. An error in our code seemed to explain it. Fixing the error changed nothing. The collection's official script plateaus the same way: the published recipe has aged with the libraries. The most striking figure of 2018, a t of 9 between two groups of the same program, finds its explanation: the script Peter Henderson published measures the spread between episodes and ignores the spread between random seeds. Applied to our TRPO runs, it exceeds 9 in 38% of random draws. On our four algorithms, the best one changes with the task, but PPO gets five times more steps than SAC and CrossQ: at equal budget and with twenty random seeds, CrossQ leads on all four tasks. Physics modified by 20% upends the ranking on Hopper: the leader ends last there.

# Two talks in 2018

**Vancouver, then Montreal.** In spring 2018, Joelle Pineau, a professor at McGill University in
Montreal and head of Facebook's artificial intelligence research lab in that city, takes the stage
at ICLR (*International Conference on Learning Representations*) in Vancouver. In December she gives
an expanded version of the talk at NeurIPS (*Neural Information Processing Systems*) in Montreal.
ICLR, NeurIPS and ICML (*International Conference on Machine Learning*) are the three leading
conferences where machine learning research gets published. Her ICLR talk is titled
"Reproducibility, Reusability, and Robustness in Deep Reinforcement Learning". The NeurIPS one,
given as the Posner Lecture, is titled "Reproducible, Reusable, and Robust Reinforcement Learning".

**A simple question.** When one team publishes a result, does another team that follows the recipe
get the same one? Pineau starts from a survey by the journal *Nature*: of 1,576 researchers across
all disciplines, more than 70% said they had already failed to reproduce a colleague's experiment
[@baker2016reproducibility]. In the same survey, 52% of researchers saw a "significant"
reproducibility crisis and 38% a "slight" one. Pineau put the same question to twenty machine
learning specialists at a workshop in December 2017: 80% of them saw a crisis, slight or significant
[@pineau2018iclr]. She then quotes a sentence that two Stanford researchers, Buckheit and
Donoho, wrote in 1995 to condense an idea from their colleague Jon Claerbout: a scientific article
about computation is only the advertising for the research. The research itself is the complete
software environment and the full set of instructions that produced the figures
[@buckheit1995wavelab]. Then, figure after figure, she shows what her own field lacks to deserve
trust. Most of the figures come from a paper by her team, signed by Peter Henderson and co-authors
[@henderson2018matters].

**What we make of these talks.** Eight years have passed. The field has changed in size and in
terrain. In 2019, NeurIPS adopted the checklist Pineau proposed [@pineau2021improving]. Other
conferences followed with checklists of their own. We want to know what it changed in the papers
themselves. So we take her list of flaws as a grid and apply it to today's papers, then to our own
experiments. That was the rule she asked for: criticism applies to oneself first.

# What you need to know to follow along

This document is written for readers who have never trained an agent. Six notions cover everything
that follows.

**Reinforcement learning.** A program, the agent, acts in a world, the environment. At each step the
agent observes a situation, chooses an action and receives a numerical reward. It looks for the way
of acting, called a policy, that brings in the most reward overall. Our running example is called
HalfCheetah: an articulated cheetah drawn in two dimensions inside a physics simulator. The agent
drives the cheetah's six joints and earns a reward whenever the cheetah moves forward. At first the
cheetah twitches. After a million steps it runs. We speak of deep reinforcement learning
(abbreviated RL from here on) when the policy is a neural network.

**The random seed.** Training draws many numbers at random: the network's starting weights, the
exploratory actions, the cheetah's starting position. A computer builds this randomness from a
starting number, the random seed. Same program, same random seed: same result. Same program, another
random seed: another result. In this document, a "run" means one complete training with a given
random seed.

**The hyperparameter.** The network learns its weights unaided. Other settings stay in the
experimenter's hands: the learning rate, the size of the network, the number of examples processed
together. These are the hyperparameters. The result depends heavily on them.

**The baseline.** To show that a new method does better, a paper compares it with existing methods,
called baselines. The comparison is fair when every method has received the same care in tuning.

**The benchmark.** A benchmark is a set of standard tasks on which everyone compares results. For the
RL of 2018, the cheetahs, hoppers and walkers of the MuJoCo simulator (*Multi-Joint dynamics with
Contact*) [@todorov2012mujoco] served as the benchmark. For the language models of 2026, benchmarks
are collections of mathematics problems with their solutions.

**The statistical test and the confidence interval.** Two averages always differ a little. A
statistical test puts a number on the probability of observing a gap at least that large if the two
methods were in fact equivalent: this number is the p-value. By convention, p < 0.05 gets the gap
declared "significant". A 95% confidence interval gives a range of values compatible with the data:
the wider it is, the less certain the measurement. We use the Wilson interval, suited to proportions
computed on few papers [@wilson1927probable].

# From backgammon to language models

**Twenty years with a single example.** In 1995, Gerald Tesauro, a researcher at IBM, describes
TD-Gammon: a neural network that learns backgammon by playing against itself. Its version 2.1
reaches a master level "extremely close" to that of the best human players [@tesauro1995tdgammon].
In Vancouver, Pineau recounts that RL researchers cited this result for nearly twenty years as the
most remarkable in their field. AlphaGo, which beat Lee Sedol at Go in 2016, finally gave them
another example [@silver2016alphago; @pineau2018iclr].

**A field that grew very fast.** Pineau started working on RL around 1999. Around 2000, thirty-five
people filled the room at an RL workshop of the NIPS conference (the name of NeurIPS until 2018). In
2016, she counts about thirteen thousand RL papers published in the year. With such a volume, she
notes, a newcomer struggles to tell which ones really move the field forward [@pineau2018iclr].

**Errors that start to cost.** At the end of her Vancouver talk, Pineau says why these questions
matter so much to her. For a long time RL played backgammon and nothing else, so its imprecision
cost nothing. Now, she says, it is approaching problems that matter: the design of medical
treatments and the management of natural resources, energy grids and financial systems
[@pineau2018iclr]. Practitioners had doubts too. In February 2018, Alex Irpan, of the Google Brain
research team, wrote in a blog post: "Whenever someone asks me if reinforcement learning can solve their
problem, I tell them it can't. I think this is right at least 70% of the time." Pineau shows the
link to this post on screen at NeurIPS [@irpan2018rlhard; @pineau2018neurips].

**RL learns to converse.** In 2022, OpenAI describes InstructGPT, a language model fine-tuned in two
stages. Annotators first write examples of good answers, which the model learns to imitate. They
then rank several of the model's answers from best to worst. Reinforcement learning from these human
judgements (RLHF, *reinforcement learning from human feedback*) does the rest. Evaluators prefer the
answers of the 1.3-billion-parameter version of InstructGPT to those of GPT-3, which has 175 billion
parameters, a hundred times more [@ouyang2022instructgpt]. On 30 November 2022, OpenAI presents
ChatGPT, trained "using the same methods as InstructGPT" [@openai2022chatgpt].

**A reward that a program checks.** In September 2025, the Chinese company DeepSeek publishes its R1
model in *Nature*. Its first version, R1-Zero, learns to reason through RL alone, with no examples of
reasoning written by humans. Rules compute the reward. For a mathematics problem, a program compares
the final answer with the right one. For a programming problem, a compiler runs the code against
tests fixed in advance. On AIME 2024 (*American Invitational Mathematics Examination*, an American
mathematics competition), the share of problems solved at the first attempt climbs from 15.6% to
77.9% over the course of training [@deepseek2025r1]. The paper's appendices put a number on the
compute: 147,000 GPU hours (GPU for graphics processing unit), or 294,000 dollars at a rental price
of 2 dollars an hour. This count covers R1-Zero, data preparation and R1. It leaves out the training
of the starting model, DeepSeek-V3. In March 2025, the Association for Computing Machinery (ACM), a
learned society for computer science, gives its Turing Award to Andrew Barto and Richard Sutton for
developing "the conceptual and algorithmic foundations" of RL [@acm2025turing].

**What these successes share.** Each one has a world that restarts at no cost: a game board, a list
of solved problems, programming tests. Each one also receives a reward that a program computes
without error. The authors of DeepSeek-R1 say so themselves: the success of pure RL depends on a
reliable reward. When another model assigns the reward in place of rules fixed in advance, the
reward is easier to exploit [@deepseek2025r1]. Even under these conditions, the signal stays thin.
Andrej Karpathy, who took part in the early days of OpenAI, summed it up in October 2025:
"Reinforcement learning is terrible. It just so happens that everything that we had before it is much
worse." The model sometimes works for a whole minute to receive a single grade at the end, which is
then applied to every one of its actions, good and bad alike: "you're sucking supervision through a
straw" [@patel2025karpathy]. Learning this noisy gives scores that change from one random seed to
the next. Telling progress from chance then takes several runs of each experiment, with baselines
tuned as well as the method. The sixteen flaws of 2018 describe what happens when that computation
is missing.

# The sixteen flaws of 2018

Pineau backs every flaw with an example, often with a figure. We recorded the flaws in the order of
her two talks, then sorted them into four families. For each one, this document says what it is, why
it distorts a result and what Pineau showed about it. The labels F1 to F16 serve only to find a flaw
in the tables.

## The materials: what rerunning an experiment takes

**The paper published without its code (F1).** An RL paper describes its method in a few pages of
equations and prose. The program that produced the results runs to thousands of lines, full of
choices the prose never mentions. Without that program, another team rewrites everything and rarely
lands on the same numbers. That team then has no way of telling whether the gap comes from the method
or from its own rewrite. Pineau takes up Buckheit and Donoho's line: the paper alone is the
advertising, the code and the instructions that produce the figures are the product. Of the 50 RL
papers from 2018 she read, 55% link to their code.

**A missing plan for rerunning the experiment (F2).** Releasing the code leaves a gap. Rerunning
also takes the exact settings and an idea of the compute required, without which nobody knows
whether the experiment is within reach. Pineau's example is AlphaGo, the DeepMind program that beat
the Go champion Lee Sedol in 2016. The *Nature* paper is very detailed, she grants, with a long
appendix. Her slide still asks the question: is that enough? A rerun also needs the data, the expert
games, the code, the hyperparameters, the computers and the evaluation protocol. In her spoken
commentary, she explains that the expert games, the code, the search for settings and the compute
stay out of other teams' reach. A discovery that no outside lab has the means to redo stays a claim.

**Hardware and software, which belong to the result (F3).** The same code, launched on two machines,
sometimes gives two results. Graphics cards round calculations differently from processors. A new
version of a library changes a default setting. At NeurIPS, Pineau therefore shows processors,
graphics cards and a server room, then writes two items into her checklist: the paper declares "the
computing infrastructure used" and gives its code "including all dependencies".

## Tuning: hyperparameters and baselines

**The method's hyperparameters, given only in part (F4).** An RL agent depends on dozens of settings:
the learning rate, the network size, the episode length, the factor that weighs future rewards. A
single setting left out of the paper blocks reproduction: the reader takes the default value of
their library and gets something else. Pineau counts 90% of 2018 papers giving all of their method's
hyperparameters.

**How the hyperparameters were chosen, left unsaid (F5).** The final value says nothing of how it was
found. A team that tried a hundred combinations and kept the best one ran a different experiment from
a team that took its values from an earlier paper. The first team optimised on its benchmark: its
score benefits from it. The reader needs the search budget spent to obtain that number: the grid of
values or random search used, with the number of runs. Only 20% of 2018 papers state it.

**Settings that change everything and interact (F6).** Henderson and co-authors change one setting at
a time and watch the score move. Network size, activation function (the small formula each neuron
applies), reward scale with or without normalisation of the network's layers: each change shifts the
result. For PPO on HalfCheetah, going from a network of two layers of 64 neurons to one of 400 then
300 neurons drops the score from 2,201 to −1,180. Worse, the settings interact. The best network for
one algorithm stops being the best for another. A comparison between two methods then depends on the
settings chosen for each.

**Baselines tuned less carefully than the method (F7).** This flaw follows from the two before it.
The author of a new method tunes it with care, wanting it to work. The same author often takes the
baseline as it comes, with its default values. The comparison then pits a tuned method against an
untuned one. The new method wins before the race starts. Pineau counts 60% of 2018 papers giving the
hyperparameters of their baselines.

## Random seeds and statistics

**A performance measure never defined (F8).** "How do we measure the performance of the learned
policy?" Pineau asks. Several answers exist. The score at the end of training rewards the method that
finishes high. The average over the whole of training rewards the one that learns fast. The best
score reached along the way rewards the one with a lucky peak. These measures do not always rank
methods in the same order. A paper that states neither which one it uses nor what its error bars
represent stays comparable with no other paper.

**Too few runs (F9).** From one random seed to the next, the same program gives very different
scores, as we show further on. With three runs, an average depends heavily on the luck of a single
run. Yet Pineau shows a table of papers from 2015 to 2017: they launch three or five random seeds.
None reaches ten.

**Only the best runs out of N published (F10).** A team launches ten runs, keeps the five best and
publishes their average. Every number is true, yet the published one exceeds what the method
delivers on average. Pineau illustrates this with an example built for the occasion: ten curves, of
which only the three best are kept. The average goes up. The spread looks much smaller than it is.
Henderson and co-authors report that published papers proceed this way.

**Same code, another random seed: two "algorithms" (F11).** The most famous figure of the two talks
shows this flaw. Henderson and co-authors train the same program ten times on HalfCheetah, changing
only the random seed. They split the ten runs into two groups of five and plot the two average
curves, which stand clearly apart. A statistical test declares the curves different (t = −9.09,
p = 0.0016). On stage, Pineau specifies that the two groups were not sorted: each side holds "just
five runs". A reader sees two algorithms, one better than the other. There is only one program.
Chance alone therefore manufactures a publishable "improvement".

**Comparisons with no statistical test (F12).** When two methods differ by a few points, the question
is whether the gap exceeds what the luck of the random seeds produces unaided. A statistical test or a
confidence interval answers it. Without either, the reader judges by eye. The previous flaw shows
what the eye is worth. Only 5% of 2018 papers apply a test to their comparisons.

## The reach of the conclusions

**The best algorithm changes with the task (F13).** Henderson and co-authors rank four algorithms on
four tasks of the MuJoCo simulator. The algorithm that leads on the cheetah loses its lead on the
hopper or the swimmer. A paper that concludes "our method is better" from one or two tasks draws a
general conclusion from a special case. A conclusion that holds needs several tasks and an admission
of those where the method loses.

**Two implementations of the same algorithm that diverge (F14).** TRPO (*Trust Region Policy
Optimization*), an algorithm from 2015, exists in several versions written by different teams.
Henderson and co-authors compare three of them on HalfCheetah with the same network: they finish at
1,939, 834 and 205. Code choices that the original paper leaves undetailed, such as the optimiser of
the value function, account for part of the score. A paper that compares its method with "TRPO"
without saying which implementation it took is in fact comparing its method with an anonymous
program.

**Evaluation in the training conditions (F15).** In classical machine learning, a model is evaluated
on data it has never seen, because that is the only way to know whether it learned a general rule or
merely memorised examples. A pupil who saw the exam paper the day before passes without having
understood anything. In RL, the agent is often evaluated in the very world where it trained, with the
same random seeds. Pineau projects a sentence she puts up for debate: "RL is the only case of machine
learning where it is acceptable to test on your training set." She then proposes a roadmap: separate
the training and test random seeds, separate the tasks, add natural image backgrounds, move to
photorealistic simulators [@zhang2018dissection; @zhang2018natural]. Only 10% of 2018 papers evaluate
on held-out conditions.

**Benchmarks too simple, easy to learn by heart (F16).** Pineau judges many RL benchmarks
"ridiculously simple": situations described by few numbers (MuJoCo), few possible actions (the Atari
games), few starting situations, deterministic transitions and rewards, the whole thing weighing less
than 100 kilobytes. A large enough agent memorises the right sequence of actions there without
understanding anything about the world, the way a pupil recites a times table without knowing how to
multiply [@machado2018revisiting]. A success on these benchmarks then says little about the method.

**The inventory.** The table below lists the sixteen flaws with their source in the slides and the
instrument that measures each one in this document. The next section describes the instruments.

| | The flaw shown in 2018 | Where Pineau shows it | What measures it here | Where we stand on 24 November 2026 |
|:----|:-----------------------------------------|:----------------|:----------------|:----------------------|
| F1 | The paper published without its code | slide 6 at ICLR, page 29 at NeurIPS | criterion Q5 | heeded |
| F2 | A missing plan for rerunning the experiment, as with AlphaGo | slides 9 to 12 at ICLR | criteria Q3 and X7 | partly heeded: compute gets quantified |
| F3 | Hardware and software, which belong to the result | pages 34 and 35 at NeurIPS | criteria X7 and Y10 | partly heeded: software versions remain rare |
| F4 | The method's hyperparameters, given only in part | page 29 at NeurIPS | criterion Q3 | no detectable change |
| F5 | How the hyperparameters were chosen, left unsaid | page 29 at NeurIPS | criterion Q6 | no detectable change after correction |
| F6 | Settings that change everything and interact | slides 24 and 25 at ICLR | criterion Y9 | heeded |
| F7 | Baselines tuned less carefully than the method | slide 25 at ICLR, page 29 at NeurIPS | criteria Q4 and X4, experiment E6 | no detectable change, still rare |
| F8 | A performance measure never defined | slides 26 and 27 at ICLR | criteria Y1 and Y2, experiment B3 | no detectable change, measure usually defined; it moves the leader on two tasks out of four, on one at twenty seeds |
| F9 | Too few runs, three or five, never ten in her table | slide 28 at ICLR | criterion X1, experiment E5 | not heeded; five random seeds mislead nearly one time in three between close algorithms |
| F10 | Only the best runs out of N published | slides 29 and 30 at ICLR | criterion X3, experiments E1 and E4 | rare in both years; the mean inflates by a third |
| F11 | Same code, another random seed: two "algorithms" | slide 31 at ICLR, page 22 at NeurIPS | experiments E1 and B1 | qualified: the t of 9 comes from a test on episodes |
| F12 | Comparisons with no statistical test | page 29 at NeurIPS | criteria Q8, X2, Y11 and Y12 | partly heeded: error bars, no test |
| F13 | The best algorithm changes with the task | slides 20 and 21 at ICLR | criteria Y3 and Y4, experiment E2 | no detectable change; the best algorithm changes with the task, except at equal budget with twenty seeds |
| F14 | Two implementations of the same algorithm that diverge | slides 22 and 23 at ICLR | criterion Y5, experiment E3 | no detectable change; two PPOs indistinguishable at ten seeds, distinct on two tasks at twenty |
| F15 | Evaluation in the training conditions | pages 36 to 51 at NeurIPS | criteria Q7 and Y8, experiment E7 | no detectable change with the same grid; modified physics reverses the ranking on Hopper |
| F16 | Benchmarks too simple, easy to learn by heart | pages 43 to 50 at NeurIPS | criteria X6 and Y7 | no detectable change |

: The sixteen flaws Joelle Pineau showed in 2018 in deep reinforcement learning (RL), labelled F1 to F16. For each one: the slide of her talk at ICLR (International Conference on Learning Representations) or the page of her NeurIPS (Neural Information Processing Systems) document that shows it, the reading criterion or the experiment that measures it in this document, then the verdict as of 24 November 2026. The verdict sets our 50 classical RL papers from 2026 against our reading of 50 papers from 2018, with the same grids and the same readers.

# How we measure

## The survey: rereading the papers with Pineau's grid

**The grid.** To put numbers on the flaws of 2018, Pineau had read 50 RL papers published that year
and scored each one on eight criteria. Does the paper have experiments? Does it use neural networks?
Does it give all the hyperparameters of its method, those of its baselines, the link to its code, how
the hyperparameters were chosen, a held-out evaluation, a statistical test? We call these eight
criteria Q1 to Q8. We add seven more, labelled X1 to X7, drawn from her ICLR talk: the number of runs,
the uncertainty reported, the selection of the best runs, the fair tuning of baselines, the paper's
family, the number of model families tried, the compute reported.

**A second grid.** The fifteen criteria leave some flaws unmeasured. A second grid of twelve
criteria (Y1 to Y12) fills the gaps: measure defined, error bars defined, number of tasks, tasks
where the method loses, implementation of the baselines, excluded runs, benchmark versions,
generalisation test, sensitivity to settings, software dependencies, type of uncertainty, recent
statistical tools. We wrote it with its decision rules, dated 9 November 2026, in
`study/PROTOCOL.md`, before any reading. The agents then applied it to every paper, with a
quotation for each decision.

**The papers from 2026.** We took every paper from ICLR 2026, ICML 2026 and NeurIPS 2025 whose title
mentions reinforcement learning: 1,252 out of 17,836. A first random draw kept 50 of them. Among
these, 27 apply what they call RL to large language models (for convenience, we file them under "RL on large models"), 14 belong to classical RL (robotics, games, control)
and 9 are theoretical, 5 of them with no experiment at all. The percentages in this document are
computed on the papers that have experiments.

**Two samples enlarged.** With 14 classical RL papers and 12 papers from 2018, our first version
left a gap of 30 points undetectable. Before drawing or reading a single extra paper, we wrote into
the protocol how to enlarge both samples. Our reading of 2018 grows to 50 papers: 38 papers drawn
at random from the RL papers of ICML, NeurIPS and ICLR 2018, the three conferences Pineau names,
join the original 12. Of these 50 papers, 48 have experiments. Classical RL in 2026 grows to 50
papers as well: 36 papers taken from a queue, the other 2026 papers in a randomly drawn order, join
the 14 of the first draw. A first screen on the title skips papers that announce a language model
("LLM", "reasoning", "RLHF", "GRPO" and similar terms). We read 70 papers from this queue. The
first 36 classical RL papers, in the order of the draw, form the sample. The 18 papers on language
models and the 3 theoretical papers read before the last of them stay apart: the title screen had
already filtered out many others like them, so they do not form a sample.

**Who reads the papers.** Language model agents do the reading: programs that read the whole PDF,
appendices included, then fill in the grid. To keep an agent from inventing anything, each decision
comes with a verbatim quotation from the paper and its page number, which anyone checks in
`study/codes/` and `study/codes_v2/`. Ten papers from the first draw were read a second time by
another agent, which did not see the first reading. With the first grid, the two readings agree on
127 decisions out of 130 (98%). Cohen's kappa, which removes the share of this agreement due to
chance, ranges from 0.74 to 1 depending on the criterion. With the second grid, on the same ten
papers, agreement is complete on nine criteria out of twelve. It drops to 90% on excluded runs
(Y6), to 80% on the implementation of the baselines (Y5, kappa 0.52) and to 60% on the performance
measure (Y1, kappa 0.31). Ten more papers, drawn at random from the added ones, were read twice
with both grids: agreement reaches at least 80% on each of the 23 criteria. It is complete on seventeen
of them. All these agreements are computed on the raw readings, before the harmonisation described
below. Agreement between two machines remains agreement between machines. No human reread the
papers blind: each decision quotes the paper with its page, so anyone can check it in
`study/codes/` and `study/codes_v2/`.

**Harmonisation.** Two agents sometimes read the same rule in two ways. Before computing a single
percentage, we reread every code, criterion by criterion, then wrote the rules that settle the
ambiguous cases. Each one is dated in the list of deviations from the protocol (`study/PROTOCOL.md`,
deviations 17 to 19): after a pilot reading of three papers, then for the paper's family before
freezing the classical RL sample, finally for the whole second grid. That last harmonisation
changes 80 codes, each with its reason in `study/overrides_v2.json`. It applies to both years. The
project pages given as links to code were visited on 9 November 2026: two of them do not lead to
the paper's code. For three criteria of the first grid (keeping the best runs, fair tuning of the
baselines, quantified compute), we added no rule. A new rule would have touched only the added
papers. The two years would then have been read with two different grids, a fault we had already
had to correct once.

**Comparing two samples.** Pineau's 50 papers form a sample too, like each of ours. With another
draw, her 55% of linked code would have come out between 41% and 68%. Treating any figure as exact
would inflate the certainty of our verdicts. So we compute the gap between two samples with its own
confidence interval (the Newcombe interval), then run Fisher's exact test, which gives the p-value.
When eleven criteria are tested together, one of them ends up crossing the threshold by chance: the
Holm correction raises the threshold accordingly. We apply it separately to the eleven criteria of
the first grid and to the twelve of the second. A criterion "has changed" when the gap clears the
threshold after this correction. The script `study/extension_stats.py`, written before any reading
of the added papers was pooled, runs all these calculations.

**Our grid reads 2018 differently from Pineau.** How Pineau drew her papers and how she settled the
doubtful cases remain unknown. Our 48 experimental papers from 2018 show that our reading departs
from hers on two criteria. All of the method's hyperparameters are given in 55% of papers by our
reading, against 90% by hers: a gap of −35 points, from −50 to −17 with its interval, which survives
the correction (p = 0.001). Held-out evaluation goes the other way: 33% by our reading, against 10%
by hers, a gap of +23 points, from +7 to +39 (p = 0.03). Baselines and code lean the same way as
hyperparameters, 35% against 60% and 31% against 55%, without passing the correction (p = 0.06
each). Our grid is therefore stricter than hers on what the paper gives. It is broader on what counts
as held out.

**A verdict with the same grid on both sides.** Comparing our 2026 papers with Pineau's figures
would mix two changes: the change in practice and the change of grid. So a verdict in this document
rests only on the comparison with the same grid: our 50 classical RL papers from 2026 against our
reading of 50 papers from 2018, with the same grids and the same readers. The protocol fixed this
comparison before any reading of the added papers. Pineau's figures are still shown, as context,
with this warning.

## The experiments: redoing 2018 with the tools of 2026

**A protocol written in advance.** The experimental protocol (`sim/SIM_PROTOCOL.md`) dates from
8 November 2026, before the first training run. It fixes the algorithms, the tasks, the number of
random seeds and the analyses. Any later change goes into a list of "deviations", together with a
note of what we had already seen when we decided it. Every run stays in the results.

**The tools.** We use the tasks of Henderson and co-authors in their 2026 version: HalfCheetah,
Hopper (a one-legged hopper), Walker2d (a two-legged walker) and Swimmer (a swimmer), in the MuJoCo
simulator and the Gymnasium 1.1.1 library [@towers2024gymnasium]. Four algorithms compete. PPO
(*Proximal Policy Optimization*) [@schulman2017ppo] appears in two libraries, Stable-Baselines3 in
PyTorch [@raffin2021sb3] and its rewrite in JAX. SAC (*Soft Actor-Critic*) [@haarnoja2018sac] and
CrossQ, a descendant of SAC published in 2024 [@bhatt2024crossq], complete the set. Each pair of
algorithm and task gets ten random seeds, then twenty to consolidate (deviation 12). Experiment E1
gets thirty. Evaluation runs on random seeds
never seen in training, then on modified physics (masses multiplied by 1.2, friction by 0.8).

**Seven experiments.** E1 trains PPO thirty times on HalfCheetah to study the spread due to random
seeds. E2 ranks the four algorithms on the four tasks. E3 compares the two implementations of PPO. E4
measures the effect of keeping the three best runs out of ten. E5 puts a number on how many random
seeds it takes to recover the right ranking. E6 compares a tuned baseline with a baseline left at its
default values. E7 measures what the modified physics costs.

**The large language model strand.** RL's vocabulary has also reached the generative AI models that write text: some of RL's algorithms are borrowed (with a vague resemblance) to fine-tune their answers, with no agent acting in a world. The model
receives a mathematics problem, its answer gets checked and the correct answers get rewarded. We use
GRPO (*Group Relative Policy Optimization*), one of the most widespread algorithms
[@shao2024deepseekmath]. We wrote it ourselves and ran it on two small open models, Qwen2.5 with
0.5 billion parameters [@qwen2025qwen25] and Llama 3.2 with 1 billion [@meta2024llama32;
@grattafiori2024llama3]. Each model trains twice: with the true reward, then with a reward decided
by a coin toss. The protocol (`sim/llm/LLM_PROTOCOL.md`) announces this small scale in advance.

# The materials: code, settings, compute (F1 to F3)

The following table gathers, flaw by flaw, the reading criteria behind a verdict. The sections that
follow discuss it.

| Reading criterion | Flaw | Our reading of 2018 | Classical RL in 2026 | Gap in points, with 95% interval |
|:--------------------------------|:------|---------------:|---------------:|-----------------:|
| Q5, the code is linked | F1 | 31% (15 of 48) | 74% (37 of 50) | **+43 [+23, +58]** |
| Q3, all of the method's hyperparameters are given | F2, F4 | 55% (26 of 47) | 72% (36 of 50) | +17 [−2, +34] |
| X7, the compute used is quantified | F2, F3 | 27% (13 of 48) | 58% (29 of 50) | **+31 [+11, +47]** |
| Y10, library versions are given | F3 | 2% (1 of 48) | 8% (4 of 50) | +6 [−4, +17] |
| Q6, how the hyperparameters were chosen is described | F5 | 26% (12 of 47) | 48% (24 of 50) | +22 [+3, +39] |
| Y9, sensitivity to a hyperparameter is shown | F6 | 44% (21 of 48) | 80% (40 of 50) | **+36 [+17, +52]** |
| Q4, all of the baselines' hyperparameters are given | F7 | 35% (17 of 48) | 29% (14 of 49) | −7 [−25, +11] |
| X4, the baselines are tuned with the same care | F7 | 13% (6 of 48) | 16% (8 of 49) | +4 [−11, +18] |
| Y1, the performance measure is defined | F8 | 79% (38 of 48) | 78% (39 of 50) | −1 [−17, +15] |
| X3, only the best runs are kept | F10 | 19% (9 of 48) | 14% (7 of 50) | −5 [−20, +10] |
| X2, an uncertainty is reported | F12 | 63% (30 of 48) | 88% (44 of 50) | **+26 [+8, +41]** |
| Q8, a statistical test is applied | F12 | 6% (3 of 48) | 12% (6 of 50) | +6 [−7, +18] |
| Y12, a statistical tool from after 2018 is used | F12 | 2% (1 of 48) | 14% (7 of 50) | +12 [+1, +24] |
| Y5, the origin of the baselines' code is stated | F14 | 46% (22 of 48) | 41% (20 of 49) | −5 [−24, +14] |
| Q7, evaluation uses held-out conditions | F15 | 33% (16 of 48) | 45% (22 of 49) | +12 [−8, +30] |
| Y8, a generalisation test is run | F15 | 23% (11 of 48) | 34% (17 of 50) | +11 [−7, +28] |
| Y7, benchmark versions are given | F16 | 23% (11 of 48) | 26% (13 of 50) | +3 [−14, +20] |

: The reading grid applied with the same grid on both sides. For each criterion: the share of papers that meet it in our reading of 2018, then in our 50 classical reinforcement learning papers from 2026. The last column gives the gap between these two columns, with its 95% Newcombe interval. In bold, the four gaps that pass the Holm correction for multiple comparisons. For X3, a lower share is better. Pineau's figures, read with another grid, come further down as context. A denominator below 48 or 50 marks papers where the criterion does not apply (no baseline compared, for instance). Data: `study/extension_stats.json`.

**Four changes, with the same grid.** The next figure draws the last column of the table, from the
largest gap to the smallest. An interval that stays clear of the zero line signals a change. The
first four also pass the Holm correction: linking the code, sweeping a hyperparameter, quantifying
the compute and reporting an uncertainty. Two more intervals narrowly avoid zero without passing
the correction: how the hyperparameters were chosen (Q6) and recent statistical tools (Y12). For
the eleven other criteria, we detect no change. Each interval spans twenty to forty points: a
change of ten points could still go unnoticed.

![Gap between our 50 classical reinforcement learning papers from 2026 and our 50 papers from 2018, read with the same grids and the same agents, in percentage points, criterion by criterion. The dot is the observed gap, the bar its 95% Newcombe interval. Above zero, the practice is more frequent in 2026. The four criteria on the left pass the Holm correction for multiple comparisons. For keeping the best runs (X3), a negative gap is progress.](figures/ecarts-classique-en.svg){width=100%}

**Pineau's figures, as context.** The next two figures compare the 45 experimental papers of our
first 2026 draw, large language models included, with Pineau's figures. They mix two changes, the
change in practice and the change of grid. Three intervals stand well away from zero: the method's
hyperparameters and those of the baselines, both down, then held-out evaluation, up. The sections
on F2, F7 and F15 separate out the share of the grid in each.

![Joelle Pineau's grid for reading deep reinforcement learning papers, applied in 2018 and in 2026, as context. Each row is a reading criterion. The 2018 dot gives the share of the 50 papers read by Pineau that meet the criterion. The 2026 dot gives the share among the 45 experimental papers of our first draw from three leading machine learning conferences (ICLR 2026, ICML 2026 and NeurIPS 2025), large language models included. The two dots do not come from the same grid: our reading of 2018 finds, for instance, 55% for the method's hyperparameters where Pineau found 90%. The statistical test, left out of the drawing, goes from 5% to 4%.](figures/remesure-dumbbell-en.svg){width=100%}

![Gap between the share of the 45 experimental papers of our first 2026 draw and that of the 50 papers from 2018 read by Joelle Pineau, criterion by criterion, in percentage points. The dot is the observed gap, the bar its 95% Newcombe interval, which accounts for the uncertainty of both samples. Above zero, the practice is more frequent in 2026. The gap mixes the change in practice with the difference between our grid and Pineau's: it serves as context. The verdicts come from the comparison with the same grid.](figures/ecarts-pineau-en.svg){width=100%}

**Code, linked in three papers out of four (F1).** In classical RL, linking the code rises from 31%
of papers in 2018 to 74% in 2026: a gap of 43 points, from 23 to 58 with its interval, which
survives the correction (p = 0.0004). The flaw is heeded. The official report on the NeurIPS 2019
reproducibility programme points the same way: the share of accepted papers with code rises from
under 50% to 74.4% [@pineau2021improving]. Across the whole first draw, large language models
included, the share is 67%. One classical RL paper in four remains an advertisement without the
product.

**The plan for rerunning, partly delivered (F2).** The compute used is quantified in 58% of
classical RL papers from 2026, against 27% in 2018: +31 points, from +11 to +47, a gap that survives
the correction (p = 0.02). All of the method's hyperparameters are given in 72% of papers, against
55% in 2018: we detect no change (p = 0.58). The apparent drop against Pineau's 90% comes from our
grid, which is stricter than hers. The flaw is partly heeded: compute gets quantified, while more
than one paper in four still lacks the complete settings.

**Infrastructure quantified, versions left unsaid (F3).** Quantified compute counts for F3 too. RL on
large models has turned compute into a budget line of its own [@khatri2025art]: a single 2025 study
on scaling RL for these models used more than 400,000 GPU hours. Versions of software libraries
remain rare: 4 classical RL papers out of 50 give them in 2026, against 1 out of 48 in 2018
(criterion Y10). Across the whole first draw, a single paper out of 45 gives them. The flaw is
partly heeded.

# Tuning: hyperparameters and baselines (F4 to F7)

**How to tune, still seldom described (F4 and F5).** In classical RL, all of the method's
hyperparameters are given in 72% of 2026 papers, against 55% in 2018, with no detectable change. How
they were chosen is described in 48% of 2026 papers, against 26% in 2018: a gap of 22 points, from
3 to 39 with its interval. Taken alone, this interval avoids zero. Yet we test eleven criteria
together: after the Holm correction, the gap no longer clears the threshold (p = 0.24). So we detect
no change after correction, without being able to rule one out.

**Settings that change everything (F6).** The literature has confirmed the observation of Henderson
and co-authors at large scale. In 2020, a team from MIT (Massachusetts Institute of Technology) and
Two Sigma shows that optimisations present only in the code, or described as details, explain most
of the advantage of PPO over TRPO [@engstrom2020implementation]. In 2021, a Google team trains more
than 250,000 agents to measure the effect of more than fifty choices [@andrychowicz2021matters]. Do
papers show their own sensitivity to settings? Criterion Y9 asks whether at least one of the
method's hyperparameters is swept, with the result shown. In classical RL, 80% of 2026 papers do
so, against 44% in 2018: a gap of 36 points, from 17 to 52, which survives the correction
(p = 0.004). The flaw is heeded. The first draw, large models included, gives a similar level:
32 papers out of 45.

**Baselines, still seldom described (F7).** All of the baselines' hyperparameters are given in 29%
of classical RL papers from 2026, against 35% in our reading of 2018. Papers that say they tuned
their baselines with the same care as their method go from 13% to 16%. We detect no change: the
practice stays rare in both years. Against Pineau's 60%, the drop looked sharp. Part of it comes
from our grid, which finds 35% in 2018. The rest comes from papers on large language models, which
rarely describe their baselines: the whole first draw falls to 18%.

**A baseline that collapses (E6).** Our experiment E6 set out to illustrate the flaw. It pits PPO on
Hopper with the library's default values against PPO with the settings published by the RL
Baselines3 Zoo collection [@raffin2020zoo], the reference settings for this library. On the first
pass, the default version reaches an interquartile mean of 2,877 (interval 2,268 to 3,369), the
tuned version 1,003 (interval 856 to 1,146). The interquartile mean (IQM) discards the lowest
quarter and the highest quarter of the runs, then averages the rest [@agarwal2021precipice]. Did the
published settings really do three times worse than the default values? The result looked too good.
While checking it, we found an error on our side: our code normalised observations with a discount
factor of 0.99, while the collection uses the algorithm's own factor, 0.999. We reran the corrected
recipe with ten random seeds per condition, on Hopper in its versions 4 and 5. We decided on this
diagnosis after seeing the first result, as the protocol declares.

**Fixing the error changes nothing.** The corrected recipe scores 1,012 (interval 902 to 1,135) on
version 5 against 984 (interval 773 to 1,002) on version 4, the one the collection was tuned for.
The default values score 2,423 (interval 1,657 to 3,058) on version 4. The probability that a
corrected run beats a run with the error is 0.47, as good as a coin toss. Our error was real, yet it
does not explain the gap. Two possibilities remain. Either the published recipe really does worse
than the default values with current library versions, or our way of applying it still differs from
the collection's. To settle the question, we trained ten agents with
the collection's official script, then evaluated them with our protocol, as the protocol set out
before these runs.

**The published recipe also plateaus with the official script.** The ten official agents score
995 [821, 1,006], as much as our corrected recipe (984 [777, 1,002]). The default values score
2,423 [1,687, 3,058]. An official agent beats a default agent with a probability of only 0.09.
The gap survives Holm's correction (p = 0.001). Our way of applying the recipe was therefore
not the cause. With the current versions of the libraries, the collection's tuned recipe does worse
than the default values on Hopper. So E6 does not show a baseline badly tuned by its authors. It
shows that a published setting ages with the software around it and that a result that looks too
good deserves checking all the way through. A single setting freezes the robot today: with a discount
factor of 0.99 instead of 0.999, the recipe scores 2,649 [1,671, 3,377], ahead of the recipe at 0.999
(Holm p = 0.003) and tied with the default values; 20% of its episodes stand without moving forward,
against 87% at 0.999.

# Random seeds and statistics (F8 to F12)

**The measure, usually defined (F8).** Criterion Y1 asks whether the paper says what the reported
number contains: the final score, the average over the last episodes, the area under the learning
curve. In classical RL, 78% of 2026 papers say so, against 79% in 2018. When error bars appear, their
meaning is defined in 38 papers out of 44 in 2026, against 25 out of 30 in 2018 (criterion Y2). So
the measure is usually defined in both years, with no detectable change. Y1 remains our most fragile
criterion: on the first draw, two agents agreed on only 60% of papers, before its rules were made
more precise. RL on large models offers an example of a measure that overturns a ranking. In 2025, Yang Yue and
co-authors, mostly from Tsinghua University, compare models before and after RL with a verifiable
reward. Their measure, pass@k, gives the share of problems solved in at most k attempts. With a
single attempt, the trained model wins. With many attempts, the starting model scores higher. The
authors conclude that the trained model's reasoning paths already existed in the starting model.
Distillation, which trains a model to imitate a stronger one, brings in new paths instead
[@yue2025rlvr]. A paper that announces a gain without saying how many attempts it counts leaves the
reader unable to tell which of the two models wins. On our own curves, experiment B3 ranks our four algorithms under three measures: the final score,
the best score reached along the way and the mean of the curve. Eight pairs of algorithms change
order from one measure to another, and the leader changes on two tasks out of four. On HalfCheetah,
the mean of the curve puts CrossQ ahead of SAC. On Hopper, the best score puts PPO written in
PyTorch ahead of PPO written in JAX. None of these reversals is settled under the protocol's rule:
they pit close algorithms against each other, which ten random seeds do not separate. The mean of
the curve also covers a million steps for PPO and 200,000 for SAC and CrossQ. Between two close
algorithms, a paper that leaves its measure undefined can therefore pick its winner.

**Still five runs (F9).** Of 41 experimental RL papers from 2026, 20 leave unstated how many
independent training runs support their results. Four have only one. The median among the others is
five, the most frequent value in the table Pineau showed. The flaw was not heeded.
Cost explains part of this thrift. In 2021, Agarwal and co-authors note that three to ten runs per
task remain the norm in deep RL: five runs on more than fifty Atari games already take more than a
thousand days of graphics card compute. On Atari 100k, a benchmark with a small data budget, 50 to
100 runs are needed to estimate the median score with enough accuracy [@agarwal2021precipice].
Experiment E5 measures on our runs how many random seeds it takes. For each of our 24 comparisons
between two algorithms on one task, we draw n runs at random from each algorithm's ten, 10,000
times, and count the share of draws that recover the right order. The median is 94% with three
random seeds, 97% with five and 99% with ten. This reassuring figure comes from the wide gaps
between our algorithms. For the 7 comparisons whose gap in means stays under 20%, the median falls
to 65% with three random seeds, 71% with five, 77% with ten and 85% with twenty. With five random
seeds, a gap of this size is therefore read backwards nearly one time in three.

## Same code, another random seed (F11)

We redid the most famous experiment of 2018 at a larger scale: thirty training runs of PPO on
HalfCheetah, a million steps each, with the same code and the same hyperparameters. Only the random
seed changes.

![Thirty training runs of the same program on the same task (the PPO algorithm, Proximal Policy Optimization, on the HalfCheetah simulated cheetah). Each dot is a run, placed at the height of its final evaluation score. Only the random seed changes from one dot to the next. Mean 1,688, standard deviation 568, median 1,580. Twenty-seven runs end between 1,138 and 1,999. Three take off beyond 3,000.](figures/e1-seeds-en.svg){width=100%}

**A spread that looks nothing like a bell.** The standard deviation equals 34% of the mean. The
distribution strays far from the bell curve: a Shapiro-Wilk test, which measures this departure,
gives p = 4 × 10^−7^. Three runs out of thirty take off far above the others.

**How often does chance fool the test?** We then drew two groups from the thirty runs 10,000 times
and applied Welch's test to each pair, the version of Student's t-test that does not assume equal
variances in the two groups [@welch1947generalization]. Since both groups come from the same program,
every gap declared significant is a false positive.

![Share of 10,000 draws in which Welch's test declares two groups of runs from the same program different, at the 5% threshold. When the groups are drawn at random, the test errs less often than that threshold. When ten runs are sorted and the five best are set against the five worst, the test errs nearly one time in three.](figures/e1-false-positive-en.svg){width=90%}

| How the two groups are formed | Share of draws declared different (p < 0.05) | Apparent gap between the means, median | Apparent gap exceeded one time in twenty |
|:-----------------------------------|----------:|----------:|----------:|
| 3 runs against 3, drawn at random | 1.6% | 17% | 62% |
| 5 runs against 5, drawn at random | 1.2% | 17% | 47% |
| 10 runs against 10, drawn at random | 1.7% | 11% | 33% |
| The 5 best against the 5 worst, out of 10 runs | 31.0% | 42% | not computed |

: Experiment E1, 10,000 draws per row, all from thirty runs of one program (PPO on HalfCheetah) that differ only by their random seed. The apparent gap divides the difference between the two means by the smaller of the two. Data: `sim/analysis/e1.json`.

**Chance fools the eye, sorting fools the test.** Two groups of five runs drawn at random almost never
fool the test (1.2%). They do fool the eye: their means differ by 17% at the median and by 47% one
time in twenty, enough to draw two well-separated curves. The test goes wrong when the runs are
sorted: setting the five best runs against the five worst gives 31% false positives.

**The 2018 statistic, beyond the reach of our runs.** Henderson and co-authors tested something
other than final scores. Their caption describes a t-test averaged over the whole learning curve.
Their figure concerns TRPO [@henderson2018matters]. The groups were not sorted, Pineau specifies. So
we redid their statistic on our thirty PPO curves: a Welch test at each of the twenty evaluation
points, then the average. One time in twenty, the absolute value of the average t exceeds 1.4 when
the groups are drawn at random, 2.5 when they are sorted. None of our 20,000 draws reaches 9. We
added this analysis after the first results of E1, as the protocol declares.

**With their algorithm, still not (B1).** Two explanations remained open: TRPO spreads more than
PPO, or their calculation differed from ours. We wrote the plan before any training: thirty TRPO
runs with its default settings on the same task, then three readings of their caption. TRPO does
spread far more: its standard deviation is 48% of its mean, against 34% for PPO. Yet with groups
drawn at random, the average t exceeds 1.4 only one time in twenty, as with PPO; sorted, 1.9. The
third reading stacks the hundred points of each group's five curves as if they were independent. It
rises to 5.0 at random and 6.3 sorted. No draw, under any reading, reaches 9. This reading has a
worse defect: it declares a difference in 53% of random draws, although both groups run the same
code. Neither the spread of TRPO nor these three readings explain their figure.

**The 2018 calculation, found.** Their own p gave their calculation away. A t of 9.09 with
p = 0.0016 implies about 3.4 degrees of freedom. That pair rules out the stacked-points reading,
which has close to 200 and would give a tiny p. In June 2017, Peter Henderson had in fact published a
script with a telling name, "from the same distribution" [@henderson2017samedist]. It averages the
curves of the five random seeds of each group. Then, at each iteration, it compares the two groups
with a Welch test built on the spread between the episodes of a single iteration. The spread between
random seeds, the very one the figure was meant to show, never enters the test. The script finally
reports the mean of the t values and the mean of the p-values. Nothing proves that it produced their
figure, but its name and its output make it likely. We applied it to our thirty runs, with a plan
written before the calculation. With TRPO, the average t exceeds 9.09 in 38% of random draws, and
the test declares a difference in 43% of them. One number gives the reason: for our TRPO, the
standard deviation between the episodes of one agent is only 7% of the standard deviation between
agents. With PPO, whose episodes vary more, the same calculation never reaches 9. Our evaluation
episodes, played without randomness, differ from their training episodes: the order of magnitude,
though, comes out the same. The t of 9 needed no sorting, then. It comes from a test that counts
episodes instead of random seeds. The flaw runs deeper than the figure said: the luck of the random
seeds fooled the very test that was meant to measure it.

On our runs, then, the luck of the random seeds fools the eye far more often than it fools the test.
The flaw stands in full for anyone who compares two curves without an interval, or treats the points
of one curve as independent runs.

![Our thirty runs of PPO (Proximal Policy Optimization) and our thirty runs of TRPO, compared with the figure published in 2018. For each way of splitting ten runs into two groups of five, at random or sorted by final score, the bar gives the absolute value of the t statistic averaged along the learning curve that is exceeded one time in twenty, over 10,000 draws. The stacked-points bar treats the hundred points of each group's curves as independent observations, with groups drawn at random. The Henderson's-script bar applies his calculation, which tests the spread between episodes, to our TRPO runs, with groups drawn at random. The bar for Henderson and co-authors is the value they published, on their own runs.](figures/e1-henderson-en.svg){width=85%}

**Best of N, rare in both years (F10).** In E1, keeping the three best runs out of ten inflates the
mean by 33% (2,249 against 1,692). In papers, the practice rarely shows: 14% of classical RL papers
from 2026 let it show, against 19% in 2018, with no detectable change. In the first draw, 2 papers
out of 45 let it show. A paper that keeps its best runs without saying so escapes our reading: these
shares are minimums. Experiment E4 applies the practice to our four algorithms: each keeps only its three best runs out
of ten. The mean inflates by 32% at the median, from 6% to 84% depending on the algorithm and the
task. Of 24 comparisons, 3 change direction. Two of them pit the two versions of PPO against each
other: when the gap is small, keeping one's best runs is enough to choose the winner.

**Error bars, no test (F12).** The flaw splits in two. Reporting an uncertainty, as error bars or as a
band around the curve, has become common in classical RL: 88% of 2026 papers do it, against 63% in
2018, a gap of 26 points, from 8 to 41, which survives the correction (p = 0.04), but narrowly: without the thirteen papers read partly by another model, it no longer passes it (p = 0.07), and the same holds if the decisions found doubtful by the search against the "no" decisions are turned (p = 0.07; see the limitations). The type of
uncertainty (standard deviation, standard error, confidence interval) is named in 41 of the 44
papers from 2026 that report one, against 25 out of 30 in 2018 (criterion Y11). The statistical
test, for its part, shows no detectable change: 12% of 2026 papers, against 6% in 2018. Statistical
tools that appeared after 2018, such as the interquartile mean or the rliable library of Agarwal and
co-authors, go from 2% to 14% of papers. Their interval avoids zero, from +1 to +24 points, without
passing the correction (p = 0.66). The flaw is partly heeded: papers draw error bars and rarely run
a test.

RL on large models is the exception: in the first draw, papers on language models rarely report an
uncertainty (4 out of 27), even
though a team based mainly in Tübingen measured there, in 2025, standard deviations of 5 to 15
percentage points for one model evaluated with different sampling random seeds, on small benchmarks
such as AIME 2024 [@hochlehnert2025sober]. On the 30 problems of AIME 2024, a single extra correct
answer moves the score by 3.3 points.
Re-evaluated in a common framework, most RL methods in their
study gain little, "far below prior claims". Classical RL went through the same reanalysis. In 2021,
Agarwal and co-authors recomputed published results on Atari games with confidence intervals.
Several announced improvements dissolve into the uncertainty: one algorithm, M-IQN, claimed to beat
another, Rainbow, while their intervals overlap widely. Their paper received the NeurIPS 2021
Outstanding Paper Award [@agarwal2021precipice].

![Share of the 2026 deep reinforcement learning papers that meet each reading criterion, with its 95% Wilson confidence interval. The vertical bars show the range compatible with the 45 experimental papers of our first draw, which mixes classical RL and RL on large language models. With a sample this size, a gap of under fifteen points from 2018 blends into the luck of the draw.](figures/remesure-ic-en.svg){width=100%}

# The reach of the conclusions (F13 to F16)

**Rankings and implementations (F13 and F14).** Experiment E2 ranks four algorithms on four tasks. E3
compares PPO written in PyTorch with PPO written in JAX, using the same random seeds. E2 is finished: the best algorithm changes with the task. SAC leads on HalfCheetah, PPO written in
JAX on Hopper and Swimmer, CrossQ on Walker2d. The change is settled under the protocol's rule: SAC,
ahead on HalfCheetah, is clearly beaten on Hopper and on Walker2d. This verdict withstands the correction for multiple comparisons: with the 24 intervals made simultaneous (Bonferroni, deviation 18), 12 changes of leader stay settled, instead of 14. Yet the leader clearly beats all
the others only on Walker2d; on the other three tasks, ten random seeds do not separate it from the
runner-up. The budgets differ: a million steps for PPO, 200,000 for SAC and CrossQ. At equal budget, PPO leads on no task; with twenty seeds, CrossQ then
leads on all four (see "Twenty random seeds instead of ten", below). E3 is finished: on none of the four tasks does one version win under the
protocol's rule. The apparent gaps are wide all the same. On Walker2d, the interquartile mean is
2,158 with PyTorch and 1,272 with JAX, 41% lower, yet the two intervals still overlap with ten
random seeds. A method compared with "PPO" on this task would therefore win or lose depending on the
version chosen, with no way for ten random seeds to settle it. The papers, for their part, have been read. In classical RL, the main
conclusion rests on several tasks in 41 papers out of 50 in 2026, against 43 out of 48 in 2018
(criterion Y3). Among the papers with several tasks, 38 out of 41 show at least one task where their
method does not win, against 34 out of 43 in 2018 (criterion Y4). The origin of the baselines' code
is stated in 41% of 2026 papers, against 46% in 2018 (criterion Y5). We detect no change on these
three criteria. The first two practices were already common in 2018. The third remains a minority
practice. RL on large models more often concludes from a single task: in the first draw, only 25
papers out of 45 use several, because many train on a single dataset.

**Held-out evaluation, a rise partly due to the grid (F15).** In the first 2026 draw, 70% of papers
evaluate on held-out conditions, against 10% for Pineau: a gap of 60 points, from 42 to 73 with its
interval. Part of this gap comes from the grid, since our reading of 2018 already finds 33%. Nearly
all of the rest comes from RL on large models: 26 papers out of 27. Their benchmarks, collections of
mathematics problems, separate training problems from test problems by construction. With the same
grid, classical RL goes from 33% to 45%, with no detectable change. The generalisation test
(criterion Y8), a stricter one, evaluates on tasks, dynamics or data absent from training. It goes
from 23% to 34% of papers, again with no detectable change. So the flaw receded mostly because RL
changed terrain. Our grid, broader than Pineau's, explains another part of the gap. Classical RL
shows no detectable change of practice.

**What modified physics costs (E7).** Our agents were evaluated twice, on random seeds never seen in
training: in the physics they trained in, then with masses made 20% heavier and friction reduced by
20%. 12 pairs of algorithm and task out of 16 lose a detectable share of their score. The loss depends on the algorithm. On Hopper, PPO keeps only
22% of its score in its PyTorch version and 18% in its JAX version, while SAC keeps 64% and CrossQ 65%. On Swimmer, none loses; SAC even gains 7% there. The ranking
is upended. On Hopper, PPO written in JAX, first in the training physics, ends last in the modified
physics, where CrossQ takes the lead. On Walker2d, SAC moves from last place to second. These
rankings compare interquartile means, with no test. A ranking set in the training physics therefore says little about robustness: that is
what Pineau asked to measure by separating training from testing.

| Task | Rank | Training physics | Modified physics |
|---|---|---|---|
| HalfCheetah | 1 | SAC, 5,191 | SAC, 4,628 |
|  | 2 | CrossQ, 4,801 | CrossQ, 4,017 |
|  | 3 | PPO (PyTorch), 1,407 | PPO (PyTorch), 1,201 |
|  | 4 | PPO (JAX), 1,254 | PPO (JAX), 1,156 |
| Hopper | 1 | PPO (JAX), 3,064 | CrossQ, 1,302 |
|  | 2 | PPO (PyTorch), 2,877 | SAC, 751 |
|  | 3 | CrossQ, 2,302 | PPO (PyTorch), 609 |
|  | 4 | SAC, 1,308 | PPO (JAX), 525 |
| Walker2d | 1 | CrossQ, 5,414 | CrossQ, 2,352 |
|  | 2 | PPO (PyTorch), 2,158 | SAC, 922 |
|  | 3 | PPO (JAX), 1,272 | PPO (PyTorch), 653 |
|  | 4 | SAC, 1,236 | PPO (JAX), 581 |
| Swimmer | 1 | PPO (JAX), 112 | PPO (JAX), 114 |
|  | 2 | CrossQ, 110 | CrossQ, 111 |
|  | 3 | PPO (PyTorch), 107 | PPO (PyTorch), 109 |
|  | 4 | SAC, 47 | SAC, 50 |

: The ranking of our four algorithms on each task, in the physics they trained in, then with masses made 20% heavier and friction reduced by 20%. Each number is the interquartile mean of the final score of ten random seeds, with no interval and no test. PPO trains for a million steps, SAC and CrossQ for 200,000.

**Physics modified by degrees.** Does this upheaval hinge on a single strength? To find out, each
final policy was re-evaluated with one quantity changed at a time: masses from 0.7 to 1.3 times,
friction from 0.6 to 1.2 times, following a rule written before any computation (deviation 12 of the
protocol). The loss grows with the change. Of the 16 pairs, 3 lose a detectable share of their score
with masses at 0.9 times, 9 at 1.1 times, 12 at 1.2 times and 11 at 1.3 times. Friction matters less,
except at 1.2 times (9 pairs). On Hopper, PPO written in JAX, first in the original physics, is no
longer first at 10 strengths out of 12. These rankings still carry no test, but they no longer hinge
on a single chosen strength. Data: `sim/analysis/dose.json`.

**Twenty random seeds instead of ten.** Deviation 12 of the protocol, written on 15 November 2026
before any new training run, adds random seeds 10 to 19 to our four algorithms on the four tasks,
with the same code and the same settings. The first ten seeds remain the main result, as announced:
the figures above are theirs. The twenty seeds confirm or qualify them, and we state every
divergence. The table sets them side by side.

| Experiment | Ten seeds (0 to 9) | Twenty seeds (0 to 19) |
|:-------------------------------------|:-----------------|:-----------------|
| E2: leader on HalfCheetah, Hopper, Walker2d, Swimmer | SAC, PPO (JAX), CrossQ, PPO (JAX) | CrossQ, PPO (JAX), CrossQ, PPO (JAX) |
| E2: settled changes of leader (with Bonferroni) | 14 (12) | 10 (6) |
| E2 at equal budget: leader on the four tasks | SAC, CrossQ, CrossQ, CrossQ | CrossQ, CrossQ, CrossQ, CrossQ |
| E2 at equal budget: settled changes of leader | 3 | 0 |
| E3: tasks where one version of PPO wins | 0 | 2 |
| E4: median inflation, comparisons reversed | 32%, 3 out of 24 | seeds 10 to 19: 43%, 3 out of 24 |
| E5: close comparisons, right order with five seeds | 7, 71% | 8, 62% |
| E7: pairs that lose, that gain | 12 and 1 out of 16 | 11 and 2 out of 16 |
| B3: reversals between measures (settled) | 8 (0) | 8 (0) |
| B3 at equal budget: reversals (settled) | 4 (0) | 6 (1) |
| Physics by degrees: pairs that lose, masses at 0.9, 1.1, 1.2, 1.3 times | 3, 9, 12, 11 | 4, 11, 12, 12 |

: Our experiments at ten random seeds, the main result, then at twenty (deviations 12 and 20 of the protocol). E4 is redone separately, on seeds 10 to 19. At equal budget, PPO is read at 200,000 steps, like SAC and CrossQ. A change of leader is settled when the 95% interval of the probability of improvement excludes 0.5; a reversal in B3, when this holds for each of the two measures, in opposite directions. A comparison is close when its two means differ by less than 20%. Data: the `_s20`, `_r10`, `_equal` and `_equal_s20` files of `sim/analysis/`.

**What holds.** With twenty random seeds, the leader still changes with the task: CrossQ leads on
HalfCheetah and Walker2d, PPO written in JAX on Hopper and Swimmer. 10 changes of leader stay
settled, 6 with the Bonferroni correction. On HalfCheetah, SAC yields the lead to CrossQ: its
interquartile mean goes from 5,191 to 4,214. The gap between the two is settled neither at ten nor
at twenty seeds. On Hopper, CrossQ climbs from third to second place (2,302 then 2,792), so the lead
of PPO written in JAX over it is no longer settled. The leader now clearly beats all the others on
two tasks, Walker2d and Swimmer. Redone on seeds 10 to 19, keeping the three best runs out of ten
inflates the mean by 43% at the median, from 7% to 85%, and reverses 3 comparisons out of 24, as
many as on the first ten (E4). Modified physics still upends the ranking on Hopper, the only task
where the leader changes, and the verdicts of E7 stay the same for 14 pairs out of 16. Two change:
SAC on Walker2d no longer loses detectably (0.91, from 0.79 to 1.01), CrossQ on Swimmer gains a
little (1.03, from 1.01 to 1.04). By degrees, the V keeps its shape: with masses at 0.9, 1.1, 1.2 and
1.3 times, 4, 11, 12 and 12 pairs lose; with friction at 1.2 times, 10. On Hopper, PPO written in
JAX still loses first place at 10 strengths out of 12. At 1.0 times, the re-evaluations of the 320
policies recover their final score exactly.

**What changes.** Two results move. The two versions of PPO separate (E3): PyTorch wins on Walker2d
(2,204 against 1,435; probability that JAX does better 0.30, from 0.15 to 0.48) and JAX on Swimmer
(115 against 107; 0.79, from 0.63 to 0.91). The gaps resemble those at ten seeds; the added seeds
narrow the intervals. At forty seeds, PyTorch's lead on Walker2d passes Holm's correction (2,233 against
1,512, Holm p = 0.02). Swapping the orthogonal initialisation between the two programs does not close the gap
in a settled way (Holm p from 0.23 to 0.70): its cause remains unknown. Next, close comparisons are harder than ten seeds suggested (E5). The right
order is now that of the means of twenty runs, and the draws come from the twenty. Over the 24
comparisons, the median barely moves (93% with three random seeds, 97% with five). For the 8 close
comparisons, it falls to 59%, 62%, 67% and 74% with three, five, ten and twenty random seeds,
against 65%, 71%, 77% and 85% at ten seeds. With five random seeds, a gap of this size is read
backwards more than one time in three.

**Equal budget, the nuance that weighs.** PPO trains for a million steps, five times more than SAC
and CrossQ. Deviation 12 therefore reads PPO at 200,000 steps, on its evaluation curves, scores no
one had looked at before writing the rule. At ten random seeds, the leader still changes: SAC leads
on HalfCheetah, CrossQ on the three other tasks, and 3 changes stay settled. At twenty seeds, CrossQ
leads on all four tasks and no change is settled; on HalfCheetah, it does not even beat SAC in a
settled way. The verdict of E2, as announced, holds. But, with twenty seeds, the change of leader from
one task to the next rests largely on the five times larger budget of PPO: at equal budget, the ranking no
longer changes with the task. B3 moves little. With unequal budgets, 8 pairs change order
from one measure to another, at ten as at twenty random seeds, with no settled reversal; with twenty
seeds, the leader changes from one measure to another only on Hopper. At equal budget, 4 reversals
at ten random seeds, 6 at twenty, of which 1 is settled: on Swimmer, PPO written in PyTorch and SAC
change order between the best score reached and the mean of the curve. With twenty seeds and at
equal budget, the leader changes from one measure to another on no task.

**Benchmarks too simple, in another form (F16).** Pineau asked for the version of every benchmark, so
that anyone redoing a result works in the same world. In classical RL, 26% of 2026 papers give it for all
their benchmarks, against 23% in 2018 (criterion Y7): no detectable change. RL on large models has changed scale without
changing risk. Sixteen papers out of 27 try a single family of language models. Yet a University of
Washington team showed in 2025 that a reward drawn at random improves Qwen models in mathematics, but
not Llama or OLMo models [@shao2025spurious]. On the Qwen2.5-Math-7B model and the MATH-500
benchmark, the true reward brings a gain of 29.1 percentage points. A reward that praises a wrong
answer fixed in advance brings 24.1, a reward drawn at random 21.4. The authors trace this to a
behaviour that training amplifies without creating it: the model writes its reasoning as code,
without running it, in 65% of answers before training and in more than 90% after training with a
misleading reward. They recommend validating an RL method on several model families. A result obtained on a single family informs about that
family and proves nothing about the method.

**A length limit that distorts the gain.** Our GRPO strand brought a benchmark trap to light. The
model's answers are cut off at 160 tokens, the word pieces the model produces one by one. With the
starting model, 23 answers out of 32 hit this limit before giving a result. Every one of these
cut-off answers is wrong. With the true reward, the model learns to finish before the cut, in all ten
runs. The random reward leaves more than half of the answers cut off in six runs out of nine. Part of the measured "gain" therefore comes from a detail of
the benchmark. We now measure the share of cut-off answers at every evaluation.

![Answers of the Qwen2.5 language model with 0.5 billion parameters, before any training, on the four multiplication problems of the tenth step of our pilot run. The model drew eight answers per problem. Most hit the 160-token length limit before giving a result and are scored as wrong.](figures/grpo-truncation-en.svg){width=80%}

**Twelve GRPO runs finished.** Three random seeds per model and per reward, a hundred steps
each. On Qwen, with the true reward, first-attempt success starts at about 10% and ends at 36%, 61%
and 13% depending on the random seed: the same program gives three very different results, flaw F11
in miniature. On Llama, it starts between 23% and 25% and ends at 20%, 48% and 25%. The protocol
announced its measure in advance: the gain of each random seed, then their mean with a 95% bootstrap
interval. The mean gain is +26 points on Qwen (from +2 to +51) and +7 points on Llama (from −4 to
+22). With three random seeds these intervals stay very rough, and the one for Llama contains zero:
we cannot say that GRPO makes Llama better here. With the random reward, success falls to 1% or less
in all six runs. On Qwen, the share of cut-off answers ends between 59% and 98%, while it ends
between 0% and 29% with the true reward. On Llama, two runs end with 99% and 100% of answers cut
off; the third cuts off only 2% and no longer gives a single correct answer. The crashes came from
GPU work cut short by macOS: three Qwen runs therefore ran on CPU, including the one that ends at
13%, and we cannot separate the effect of the random seed from that of the hardware for this run.
The six Llama runs ran overnight on GPU, and the safeguards recomputed between 0 and 7 updates per
run.

**Twenty GRPO runs, five random seeds.** Deviation 14 of the protocol, written before any new run,
added random seeds 3 and 4 for both models and both rewards: eight runs more, with the same code and
a hundred steps each. Seven reach step 100. The eighth, Llama with the random reward and random seed
4, stops two nights in a row at its first update, on the safeguard against a non-finite gradient.
Deviation 16 counts this second failure as a result: the Llama configuration with the random reward
is summarised over its four finished runs. On Qwen, with the true reward, the two new runs end at
13% and 0%. The mean gain over five random seeds falls to +14 points, from −3 to +34: the interval
now contains zero. The gain we read on Qwen with three random seeds no longer holds. On Llama, the
two new runs end at 27% and 33%. The mean gain is +6 points, from −0.4 to +15: zero stays inside.
With the random reward, the gain is −10 points on Qwen (from −11 to −9) and −24 points on Llama (from
−24 to −23). Replacing the missing Llama gain by the smallest gain of the nineteen finished runs
changes little (−24, from −24 to −23). Replacing it by the largest, +51, lifts the mean to −9, with
an interval from −24 to +21.

**Hardware and random seed, mixed up on Qwen.** The Qwen gain with the true reward comes from the two
runs made on GPU, random seeds 0 and 1: +26 and +51 points. The three runs with the true reward that
ran on CPU (random seeds 2 to 4) have a mean gain of −2 points, from −11 to +4. The four CPU runs
with the random reward (random seeds 1 to 4) have a mean gain of −11 points, from −11 to −10. On CPU
alone, the true reward brings Qwen no detectable gain. Two GPU runs against three CPU runs do not
separate the two causes, because the hardware changed with the random seed. Data:
`sim/llm/results/gains_5.json` and `extra_5.json`.

**Forty GRPO runs, ten random seeds.** Deviation 20 of the protocol, written before any run, reruns
the whole experiment: ten random seeds per model and per reward, no repetition penalty, every run on
the GPU, a pilot on problems kept out of the test set, 300 test problems and a greedy accuracy
measured at 512 tokens. All 40 runs reach step 100; six failed once and finished when relaunched. The
main contrast is established for both models: the true reward beats the randomly drawn reward by
+11 points of pass@1 for Qwen (from +2 to +20) and by +24 points for Llama (from +21 to +27). It comes
from the fall under the coin flip, which destroys the model in all twenty runs. Under the true
reward, pass@1 does not go up (−4 points for Qwen, −1 for Llama) and greedy accuracy at 512 tokens
goes down, from 32% to 13% for Qwen and from 70% to 29% for Llama, two established falls. GRPO does
not teach these small models to multiply any better. Data: `sim/llm/results/c7_stats.json`.

**Why greedy accuracy falls, read after the fact.** Deviation 27 of the protocol, written after the
results, rereads the kept answers; its numbers are descriptive, with no test. The reward scores answers
sampled at temperature 1. At step 0, on the same problem, a sampled answer that gives the product without
working it out is right 20 points more often than a worked one for Llama, 27 points for Qwen, on average,
and in the same direction for each of the ten random seeds. GRPO therefore pushes towards the direct answer: from 13% to 90% of sampled answers for
Llama. Llama's greedy answer used to work the calculation out (69.9% accuracy); once direct, it is worth no
more than the model's mental arithmetic (28.9%). The two Qwen groups do not differ at the start: for seeds
4, 9 and 5, no training answer is right any more from steps 67, 71 and 80 on, and with no right answer,
GRPO has no gradient left. Data: `sim/llm/results/c7_explore.json`.

# The remedies: a checklist and a reproducibility challenge

**The checklist.** Pineau went beyond the diagnosis. She proposed a reproducibility checklist (pages
31 to 33 at NeurIPS). For each algorithm, it asks for a clear description, a complexity analysis, the
link to the code and its dependencies. For each theoretical result, it asks for the statement, the
assumptions and the proof. For each figure, it asks for how the data were collected, the split
between training, validation and test, the excluded data, the range and method used to choose the
hyperparameters, the exact number of runs, the definition of the statistics and error bars, the
hardware used.

**The reproducibility challenge.** She also presented the ICLR 2018 reproducibility challenge (slides
37 to 43 at ICLR): anyone was free to try to redo a submitted paper. The challenge grew out of her course at McGill,
where about 180 master's and doctoral students needed an end-of-semester project. According to the talk, 124 teams
or individuals signed up and 95 papers were chosen. Among the participants who answered the survey,
54.5% reproduced part of a paper and 32.7% reproduced most of it. Of the 26 authors who answered,
61% planned to update their submission. For 22% of participants, the exercise was very hard.
Finally, 79% of the 28 authors surveyed wanted their 2019 paper to go through the same review.

**What the checklist changed.** The checklist won over the institution: NeurIPS has required it since
2019 [@pineau2021improving]. Our grid says what has changed since in classical RL papers. Linked code,
quantified compute, hyperparameter sweeps and error bars progressed. The statistical test, baselines
tuned and described with care, held-out evaluation and benchmark versions show no detectable change.
Our survey does not say whether the checklist caused it: another audit sees the share of released
code rise before the checklists [@coakley2026shift].

**What authors declare.** Every NeurIPS paper comes with the checklist its authors filled in. We
recorded their answers to four questions in the proceedings version of the 30 NeurIPS 2025 papers we
had read, then set them against our reading, with a plan written before the extraction. The question
on statistical significance settles for error bars "or other appropriate information". The 18 papers
that answer yes apply no test: the checklist does not ask for the test and the papers do not run
one. On code, 5 papers out of 22 answer yes without a link to their code, 4 of them with no link even
in the proceedings version. Three say so in their own justification: the code will be released
later. On compute, 6 papers out of 21 answer yes without stating any computing time, which the
question does ask for. A ticked box therefore does not guarantee the practice it names.

**The trajectory, year by year.** A before-and-after on two points does not say when the change
happened. So we read 20 classical RL papers per year from ICML and NeurIPS in 2019, 2020, 2022 and
2024, drawn at random and read with both grids, appendices included, following a plan written before
the draw. ICLR is missing from these four years: its site refuses automated downloads. Ten of these papers, drawn at random, were reread blind by another agent: the
two readings agree on all ten papers for the five criteria of the table. On each of the 23 criteria,
they agree on at least 80% of the papers.

| Practice | 2018 | 2019 | 2020 | 2022 | 2024 | 2026 |
|:---------------------------------|----:|----:|----:|----:|----:|----:|
| Q5, the code is linked | 31% | 60% | 50% | 70% | 75% | 74% |
| Y9, sensitivity to a hyperparameter is shown | 44% | 35% | 45% | 60% | 85% | 80% |
| X7, the compute is quantified | 27% | 30% | 40% | 40% | 55% | 58% |
| X2, an uncertainty is reported | 63% | 80% | 85% | 95% | 100% | 88% |
| Q8, a statistical test is applied | 6% | 5% | 10% | 10% | 25% | 12% |

: Share of classical RL papers that meet each criterion, by year. 2018: our reading of 48 papers; 2019 to 2024: 20 ICML and NeurIPS papers per year; 2026: our 50 papers. With 20 papers, a share carries an uncertainty of about twenty points either way. Data: `study/trajectory.json`.

The four practices rise steadily: the trend clears the Holm correction for each of them. No clear
jump appears right after the 2019 checklist: from 2018 to 2019-2020, no gap clears the correction.
Only sweeping a hyperparameter rises clearly later, from 40% in 2019-2020 to 73% in 2022-2024. The
statistical test shows no trend. These series describe a slow rise, begun before the checklist or
with it; they do not say what caused it.

**Seven questions for reading an RL announcement.** The checklist is meant for authors. The reader of
a paper, a press release or a demonstration draws seven questions from it, none of which require
knowing how to program. Each one points to the flaws it detects.

- How many random seeds? With fewer than five runs, or with "the best runs", the result says little (F9 and F10).
- What uncertainty? An average with no confidence interval and no band around the curve gives no way to judge a gap (F11 and F12).
- Which baseline, tuned how? If the method received a month of tuning and the baseline its default values, the gap measures the month of tuning (F7).
- How many tasks, how many model families? A result obtained on a single task with a single starting model holds for that pair (F13 and F16).
- Evaluated where? An agent judged on the situations it trained on has had the chance to learn them by heart (F15).
- What code? Without published code, the reader does not know what the paper really did (F1 and F14).
- What compute? A result whose compute nobody else is able to pay for goes unreproduced (F2 and F3).

# Related work

**A measurement nobody has repeated.** We searched arXiv, OpenReview and the conference proceedings
on 9 November 2026. To our knowledge, no work reapplies Pineau's grid to recent RL papers while
calibrating it on 2018. None reruns the protocol of Henderson and co-authors with 2026 algorithms
under a protocol written in advance. Neighbouring pieces exist: they situate our contribution.

**Audits of the literature.** In 2018, Gundersen and Kjensmo scored 400 papers from the IJCAI
(International Joint Conference on Artificial Intelligence) and AAAI (Association for the Advancement
of Artificial Intelligence) conferences on how they document methods, data and experiments
[@gundersen2018state]. In 2026, Coakley and co-authors tracked 56,800 papers from five artificial
intelligence conferences from 2014 to 2024: the share that releases code and data rises from 11% to
64%. The rise begins before the checklists [@coakley2026shift]. Magnusson and co-authors measure the
effect of the checklist adopted by natural language processing conferences
[@magnusson2023nlpchecklist]. In RL, the closest audit is the one by Gorsane and co-authors: 75 papers
on cooperative multi-agent RL from 2016 to 2022, about a third of which quantify no uncertainty
[@gorsane2022marl]. All these audits leave aside single-agent RL and the 2018 grid.

**Statistical method.** Colas and co-authors compute how many random seeds it takes to detect a given
gap [@colas2018seeds]. Jordan and co-authors discuss the measure itself [@jordan2020evaluating],
then the computing cost of a rigorous comparison [@jordan2024position]. Agarwal and co-authors
contribute the interquartile mean and intervals computed by resampling [@agarwal2021precipice].
Patterson and co-authors turn this into a guide [@patterson2024empirical]. Eimer and co-authors call
for the same tuning budget for baselines as for the method [@eimer2023hyperparameters]. These works
say what to do. Our survey measures whether the community does it.

**Experiments redone.** Islam and co-authors preceded Henderson on the same tasks
[@islam2017reproducibility]. Lynnerup and co-authors rerun algorithms on a real robot arm
[@lynnerup2020survey]. Bjorck and co-authors show, for control from images, that part of the
variance between random seeds comes from runs that fail early through numerical instability.
Normalising the network's penultimate layer reduces that variance [@bjorck2022variance].

**RL on large models.** Hochlehnert and co-authors re-evaluate reasoning models and find large gaps
from one sampling random seed to the next [@hochlehnert2025sober]. Chandak and co-authors report, in
a blog post that was not peer-reviewed, starting models under-evaluated in seven papers
[@chandak2025incorrect]: the modern equivalent of the badly tuned baselines of 2018. Shao and
co-authors show the random reward that "works" [@shao2025spurious]. Our GRPO strand illustrates this
last result without claiming to discover it.

**Our contribution.** It comes from combining three pieces. A before-and-after measurement uses the
original grid, extended by a second grid and set against our own reading of 2018 with the same grid. The experiments of 2018 are redone with the
tools of 2026 under a protocol written in advance. A bridge finally links this work to RL on large
models.

# What we take from it

**Heeded in part, with no simple rule.** With the same grid, four practices changed in classical RL:
linking the code, quantifying the compute, sweeping a hyperparameter, drawing error bars. These rises
hold when the papers are split by provenance or by conference and when each reader is removed in
turn. A statistical test, baselines tuned and described with the same care
as the method, held-out evaluation and stated versions show no detectable change.

**A reading withdrawn.** An earlier version of this document drew a reading from this: Pineau was
heeded where heeding her cost almost nothing. We put it to the test, with a plan written before the
calculation. Three raters, who did not know our results, scored each practice on its cost to the
author and on the risk it poses to the conclusion. They agree with one another, but their scores do
not predict the gaps: the Spearman correlation is +0.16 for cost and −0.04 for risk, nothing that
stands out from chance. Sweeping a hyperparameter, rated costly, progressed. Benchmark and
dependency versions, rated nearly free, did not move. So we withdraw this reading. Held-out
evaluation progressed elsewhere, in RL on large models, whose collections of problems come with a
test set by construction.

**Chance fools the eye, our choices fool the test.** On our PPO runs, random seeds manufacture visible
gaps. Our choices, sorting the runs and keeping the best, turn those gaps into false positives. The
t of 9 from 2018 comes from another choice: a test that counts episodes instead of random seeds. We
draw three rules from this. Never sort the random seeds. Show an interval next to every curve. Test
on the random seeds, not on the episodes.

**The grid applies to oneself first.** In E6, we found an error in our own code, then saw that it
explained nothing. Our first GRPO indicator was measuring a length limit. We found both traps because the protocol was
written in advance and because we checked surprising results before publishing them. That was
Pineau's advice in 2018: be as critical of your good results as of your bad ones.

# Limitations

**What weakens the survey.** We list these weaknesses so that no reader has to hunt for them.

- Language model agents read the papers. Each decision quotes the paper. Two agents agree on at least 80% of papers for each criterion, with one exception. No human reread the papers blind; the quotations let anyone check every decision.
- All readers are copies of the same model (`claude-opus-5-5`); two finished on a neighbouring model
  (`claude-opus-5`) for thirteen papers. The agreement of the double readings therefore measures this
  model's stability, not the agreement of two independent readers. The exact instructions, model and
  dates of each reader are published (`study/readers/`). Without the thirteen papers, the verdicts
  hold, except reported uncertainty (X2), which no longer passes Holm's correction (p = 0.07).
- A "yes" rests on a quotation, a "no" on nothing. So we set every "no" on the verdict criteria
  against the text of the paper, with keywords fixed in advance, then had each excerpt found judged
  by an arbiter who saw neither the paper nor the year. Of 377 "no" decisions, 10 turn into "yes"
  (2 in 2018, 8 in 2026) and no verdict changes. If the 24 decisions found doubtful are turned as
  well, uncertainty (X2) and sensitivity (Y9) end just above the threshold (p = 0.07 and p = 0.05).
  Data: `study/falsify_no.json`.
- The exception is the performance measure (Y1), our most fragile criterion: 60% agreement on the first draw, before its rules were made more precise. The verdict on F8 comes with this caveat.
- Our grid reads 2018 differently from Pineau. Our comparisons with her figures serve as context, never as a verdict.
- The classical RL sample from 2026 goes through a title screen. A classical RL paper whose title contains "reasoning", "preference" or "math" had no way in. The 9 ICLR 2026 papers at the head of the queue, unreachable on the proceedings site on 9 November 2026, were skipped.
- For three criteria of the first grid (X3, X4 and X7), we added no harmonisation rule, so as to read both years with the same grid. The borderline cases found, such as compute reduced to inference time or failed seeds set aside, stay coded as the reader read them.
- With 50 papers on each side, a change of ten points can still go unnoticed.
- The population has changed: 27 of the 50 papers of the first 2026 draw deal with large language models, a family absent in 2018. Our verdicts hold for classical RL.
- The title filter ("reinforcement learning", "RL", "policy optimization" and similar terms) misses RL papers whose title does not say so, in 2018 as in 2026. We measured it for 2026, with a plan written in advance: of 400 papers drawn outside the filter, 25 have an abstract that talks about RL, about 1,037 missed papers (from 708 to 1,503), 45% of the total. This is an upper bound: the rule is mechanical and also counts false positives, such as a paper where "RL" stands for representation learning. Read with both grids, 20 of these papers look like the first 2026 draw: code linked in 60% of them (67% in the draw), an uncertainty in 50% (47%). 13 deal with large language models; the 7 on classical RL are too few to put our verdicts to the test.
- The three raters of the cost and risk of each practice are language model agents, of three different sizes. Their agreement with one another does not guarantee that a researcher would score the same way.
- The 2026 papers were mostly read in their arXiv version (45 classical RL papers out of 50), the 2018 papers in the conference proceedings. An arXiv version is sometimes longer or more recent than the proceedings one. With only 5 papers read on a conference site, we cannot measure the effect of this difference.
- Pineau's 2018 draw remains unknown. Our comparisons with her figures assume a draw comparable to ours.

**The limits of the experiments.** The survey covers all sixteen flaws. All the announced experiments are done, the consolidation at twenty random seeds included. E1 and B1 are limited to a single task (HalfCheetah) and two algorithms (PPO and
TRPO). The GRPO strand remains an illustration on models of 0.5
and 1 billion parameters, far from a replication of Shao and co-authors.

# Reproducibility

The code, the protocols, the evaluation logs and the analysis scripts are in `study/`, `sim/` and
`sim/llm/`. The script `docs/figures/build.py` regenerates every figure from the results files. The
software environment is frozen in `sim/requirements.lock`.
