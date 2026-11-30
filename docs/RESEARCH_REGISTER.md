# Research Register

**Document ID:** AHAP-RES-001 · **Version:** 0.2 (Phase 0 draft; master references re-verified 2026-11-30 under founder decision D8) · **Date:** 2026-11-30
**Status:** First pass. This is a literature map built in one session by automated search, not a systematic review. It has not been independently reviewed (master §4.3, §25.3).

## How to read this register

Every source below was located during this review by search against arXiv, Crossref, PubMed/Europe PMC, OpenAlex, publisher pages or project repositories. None is cited from memory alone. The **Check** column says how far each was verified — this matters, because most were not read in full:

| Check | Meaning |
|---|---|
| **F** | Full text or the page itself was opened and the finding taken from it |
| **A** | Record opened and abstract read; the finding comes from the abstract |
| **M** | Existence, authors, title, venue and year confirmed from metadata only; the stated finding is background knowledge and **must be confirmed against the paper before it is relied on in an ADR** |
| **S** | Known only from a search snippet or secondary source |
| **U** | Could not be opened |

**Status** uses the master document's categories: **EST** established · **CON** contested · **HYP** hypothesis or theoretical framework · **UNS** unsupported by the evidence located · **ENG** an engineering result about machines, not a finding about humans.

Limits that apply to the whole register:

- Nature.com pages and PubMed were blocked from the review environment; several abstracts were read through mirrors.
- Numbers extracted from full texts came through a summarising fetch tool and should be spot-checked before being quoted.
- Sources dated 2026 are recent preprints or new publications with little or no independent replication.
- Rodent, child, clinical and narrow-task findings are flagged where known; none should be read as a universal human law (master §25.3).

---

## 1. Verification of the master document's evidence library (§25.2)

All 14 references exist and match. None was fabricated. Two had incomplete citation metadata, which master v0.2 repairs.

| # | Reference as given | Check | Result | What it supports |
|---|---|---|---|---|
| 1 | Soar overview, soar.eecs.umich.edu | F | matches | Soar is a general cognitive architecture with procedural, semantic and episodic memory and several learning mechanisms |
| 2 | Laird, *The Soar Cognitive Architecture*, MIT Press 2012 | M | matches (publisher page returned an error; confirmed by DOI record) | the book exists; detailed Soar design |
| 3 | ACT-R project site, act-r.psy.cmu.edu | F (archived copy) | live site unreachable from the review environment; verified from the Internet Archive snapshot of 2026-10-06 | describes ACT-R as "a cognitive architecture: a theory for simulating and understanding human cognition" |
| 4 | Wang & Chang, The Coding Logic of Interoception, Annu Rev Physiol 2024 | F | matches (vol. 86:301–327) | interoception relies on specialised sensors and pathways; many coding principles unresolved |
| 5 | Engelen, Solcà & Tallon-Baudry, Interoceptive rhythms in the brain, Nat Neurosci 2023 | A | matches (26:1670–1684) | review: cardiac, respiratory and gastric rhythms interact with processing of external signals; the mechanism is left open |
| 6 | Candia-Rivera et al., Neurosci Biobehav Rev 2024 | A | matches (165:105864) | a review that *proposes* a network-physiology perspective on bodily self-awareness; a perspective, not a settled mechanism |
| 7 | Harvard Center on the Developing Child, Brain Architecture | F | matches | science-communication summary, not a primary source |
| 8 | Harvard Center on the Developing Child, Serve and Return | F | matches | same caveat |
| 9 | Harvard Center on the Developing Child, third URL | F | exists; **title missing in the master document**: "What Surrounds Us Shapes Us: An Expanded Story of Early Childhood Development" | policy-oriented framing piece |
| 10 | Rugg & Renoult, The cognitive neuroscience of memory representations, 2025 | A | matches (Neurosci Biobehav Rev 179:106417) | treats episodic memory from a representational and causal perspective; retrieved information may only partly determine the content of an active memory |
| 11 | Lutz, Harkotte & Born, Sleep's contribution to memory formation, Physiol Rev 2026 | A | matches (106:363–483) | most findings fit active systems consolidation with synaptic downselection; the abstract itself calls the nature of memory transformation controversial |
| 12 | Klinzing, Niethard & Born, Nat Neurosci 2019 | A | matches (22:1598–1610) | long-term memory formation in sleep as active systems consolidation embedded in global synaptic downscaling; evidence mainly from humans and rodents |
| 13 | Seth & Bayne, Theories of consciousness, Nat Rev Neurosci 2022 | A | matches (23:439–452) | it is unclear how current theories of consciousness relate to each other or whether they can be empirically distinguished |
| 14 | "Recent integrative review … (2026)", PMC13406589 | F | exists; **full citation missing in the master document**: Perera Molligoda Arachchige, Svet & Svet, "Consciousness in the Brain: An Integrative Review of Contemporary Theories", Brain Sciences 16(7):745, 2026, doi 10.3390/brainsci16070745 | concludes no theory fully explains consciousness; quality not assessed — Seth & Bayne is the more established review |

**Corrections applied in master v0.2 (founder decision D8):** the title of item 9 and the full citation of item 14. Items 7–9 are summaries, to be cited as motivation and not as mechanism.

---

## 2. Memory, sleep, working memory, dual process, consciousness

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Schacter 1999, The seven sins of memory, Am Psychol | 10.1037/0003-066X.54.3.182 | M | EST | human memory is reconstructive and error-prone |
| Johnson, Hashtroudi & Lindsay 1993, Source monitoring, Psychol Bull | 10.1037/0033-2909.114.1.3 | M | EST | source is attributed at retrieval, not stored as a tag |
| Loftus 2005, Planting misinformation, Learn Mem | 10.1101/lm.94705 | M | EST | misinformation effect |
| Scoboria et al. 2017, mega-analysis of false-memory implantation, Memory | 10.1080/09658211.2016.1260747 | A | EST effect; CON rate | 30.4% of 423 cases coded as false memories; rate depends on coding |
| Renoult, Irish, Moscovitch & Rugg 2019, Trends Cogn Sci | 10.1016/j.tics.2019.09.008 | A | CON | episodic and semantic memory are intertwined yet partly distinct |
| Nader, Schafe & LeDoux 2000, Nature | 10.1038/35021052 | M | EST in rodents | founding reconsolidation result |
| Hardwicke, Taqi & Shanks 2016, PNAS | 10.1073/pnas.1601440113 | A | CON | four direct replications failed to reproduce a human reconsolidation-updating effect |
| Chalkia et al. 2020, Cortex | 10.1016/j.cortex.2020.04.017 | M | CON | registered replication failure, per title |
| Berres & Erdfelder 2021, The sleep benefit in episodic memory, Psychol Bull | 10.1037/bul0000350 | A (partial) | EST, moderate | 823 effect sizes, overall g = 0.44, strongly moderated by task and design |
| Cordi & Rasch 2021, Curr Opin Neurobiol | 10.1016/j.conb.2020.06.002 | A | CON | sleep-memory effects are smaller, more task-dependent and less robust than assumed |
| Hu, Cheng, Chiu & Paller 2020, targeted memory reactivation meta-analysis, Psychol Bull | 10.1037/bul0000223 | M | not assessed | — |
| Tononi & Cirelli 2014, Sleep and the Price of Plasticity, Neuron | 10.1016/j.neuron.2013.12.025 | M | HYP | synaptic homeostasis as alternative or complement to replay |
| McClelland, McNaughton & O'Reilly 1995, Psychol Rev | 10.1037/0033-295X.102.3.419 | M | HYP (sound computational argument) | fast episodic store plus slow interleaved learner avoids catastrophic interference |
| Kumaran, Hassabis & McClelland 2016, Trends Cogn Sci | 10.1016/j.tics.2016.05.004 | M | HYP | bridge from complementary learning systems to machine replay |
| Cowan 2001, The magical number 4, Behav Brain Sci | 10.1017/S0140525X01003922 | A | EST limit; CON number | 3–5 chunks only under stated boundary conditions |
| Luck & Vogel 2013, Trends Cogn Sci | 10.1016/j.tics.2013.06.006 | M | CON | discrete-slot account |
| Ma, Husain & Bays 2014, Nat Neurosci | 10.1038/nn.3655 | A | CON | working memory as a divisible resource |
| Oberauer et al. 2018, Benchmarks for models of working memory, Psychol Bull | 10.1037/bul0000153 | A | EST | consensus list of findings; endorses neither account |
| Evans & Stanovich 2013, Perspect Psychol Sci | 10.1177/1745691612460685 | A | CON | defends a default-interventionist dual-process view |
| Keren & Schul 2009, Perspect Psychol Sci | 10.1111/j.1745-6924.2009.01164.x | M | CON | critique of two-system theories |
| Melnikoff & Bargh 2018, The Mythical Number Two, Trends Cogn Sci | 10.1016/j.tics.2018.02.001 | A | CON | the typology lacks empirical support; features do not co-vary |
| Pennycook et al. 2018, reply, Trends Cogn Sci | 10.1016/j.tics.2018.04.008 | M | CON | — |
| De Neys 2023, Behav Brain Sci | 10.1017/S0140525X2200142X | M | HYP | revised dual-process model |
| Butlin, Long et al. 2023, Consciousness in Artificial Intelligence | arXiv 2308.08708 | A | HYP framework | no current AI system is conscious; no obvious technical barrier to meeting the indicator properties; assumes computational functionalism |
| Cogitate Consortium 2025, adversarial test of two consciousness theories, Nature | 10.1038/s41586-025-08888-1 | M + S | CON | results challenge key tenets of both theories |
| IIT-Concerned et al. 2023, open letter | 10.31234/osf.io/zsr78 | M | CON | preprint, not peer-reviewed |
| IIT-Concerned et al. 2025, Nat Neurosci | 10.1038/s41593-025-01881-x | M | CON | content known from a search summary only |
| Long, Sebo et al. 2024, Taking AI Welfare Seriously | arXiv 2411.00986 | A | HYP (normative) | argues from uncertainty for assessing and preparing; does not claim any system is conscious |
| Goldstein & Kirk-Giannini 2024 | arXiv 2410.11407 | A | HYP (philosophy) | argues language agents may meet workspace conditions |

---

## 3. Human sciences

### 3.1 Emotion

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Barrett, Adolphs, Marsella, Martinez & Pollak 2019, Psychol Sci Public Interest | 10.1177/1529100619832930 | A | EST / UNS | expressions relate to emotion above chance, but vary so much by culture, situation and person that reading emotion from the face alone is unsupported |
| Elfenbein & Ambady 2002, Psychol Bull | 10.1037/0033-2909.128.2.203 | A | EST | above-chance cross-cultural recognition with an in-group advantage |
| Siegel et al. 2018, Psychol Bull | 10.1037/bul0000128 | A | UNS / CON | 202 studies: no clear autonomic signature per emotion category |
| Lindquist et al. 2012, Behav Brain Sci | 10.1017/S0140525X11000446 | A | CON | little evidence for emotion-specific brain regions |
| Russell 1980, circumplex model | 10.1037/h0077714 | M | EST as description | valence and arousal organise self-reported affect |
| Scherer 2009, component process model, Cogn Emot | 10.1080/02699930902928969 | M | CON | sequential appraisal checks |
| Barrett 2017, theory of constructed emotion | 10.1093/scan/nsx060 | M | HYP | emotions as predictive categorizations |
| Ortony, Clore & Collins 1988 (2nd ed. 2022) | 10.1017/9781108934053 | M | HYP as human model | appraisal taxonomy widely used in computational affect |

### 3.2 Needs and motivation

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Wahba & Bridwell 1976 | 10.1016/0030-5073(76)90038-6 | S | UNS | reviews did not reproduce Maslow's categories or ordering |
| Tay & Diener 2011, J Pers Soc Psychol | 10.1037/a0023779 | A | EST / UNS | needs predict well-being in 123 countries; strict ordering unsupported |
| Ryan et al. 2022, meta-review of self-determination theory, Psychol Bull | 10.1037/bul0000385 | A | EST / CON | need satisfaction predicts well-being; authored by proponents; "exactly three universal needs" contested |
| Van den Broeck et al. 2016, J Management | 10.1177/0149206316632058 | A | EST with caveats | 99-study meta-analysis; measurement cautions |
| Sterling 2012, Allostasis, Physiol Behav | 10.1016/j.physbeh.2011.06.004 | A | EST / CON | regulation is anticipatory; as a replacement for homeostasis, contested |
| Keramati & Gutkin 2014, eLife | 10.7554/eLife.04811 | A | HYP | reward as reduction of distance to a physiological set point |
| Oudeyer & Kaplan 2007, Front Neurorobot | 10.3389/neuro.12.006.2007 | M | ENG | typology of intrinsic motivation |
| Pathak et al. 2017 | arXiv 1705.05363 | A | ENG | curiosity as prediction error works in sparse-reward games |
| Burda et al. 2018 | arXiv 1808.04355 | A | ENG | prediction-based curiosity fails in stochastic settings |

### 3.3 Interoception and embodiment

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Seth 2013, Trends Cogn Sci | 10.1016/j.tics.2013.09.007 | A | HYP | interoceptive inference |
| Barrett & Simmons 2015, Nat Rev Neurosci | 10.1038/nrn3950 | A | HYP | opinion article |
| Coles, Larsen & Lench 2019, Psychol Bull | 10.1037/bul0000194 | A | EST, small | facial feedback effect significant but small and variable |
| Coles et al. 2022, Many Smiles, Nat Hum Behav | 10.1038/s41562-022-01458-9 | A | EST, small | n = 3,878 |
| Wagenmakers et al. 2016, registered replication | 10.1177/1745691616674458 | A | failed replication | effect 0.03 against an original 0.82 |
| Simmons & Simonsohn 2017, Psychol Sci | 10.1177/0956797616658563 | M | UNS | power posing lacks evidential value |
| Zamariola et al. 2018; Desmedt et al. 2018, Biol Psychol | 10.1016/j.biopsycho.2018.06.006; …2018.09.004 | A | CON | the standard interoception measure is problematic |

### 3.4 Personality and inheritance

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Laajaj et al. 2019, Sci Adv | 10.1126/sciadv.aaw5226 | A | CON | Big Five items fail to measure the intended traits in 23 low- and middle-income countries |
| Ashton & Lee 2007, HEXACO | 10.1177/1088868306294907 | M | CON | six-factor alternative |
| Roberts & DelVecchio 2000, Psychol Bull | 10.1037/0033-2909.126.1.3 | A | EST | rank-order consistency rises from .31 in childhood to about .74 at 50–70 |
| Bleidorn et al. 2022, Psychol Bull | 10.1037/bul0000365 | A | EST | stability plateaus in young adulthood; mean-level change continues |
| Polderman et al. 2015, Nat Genet | 10.1038/ng.3285 | A | EST | mean heritability 49% across 17,804 traits; little shared-environment effect |
| Vukasović & Bratko 2015, Psychol Bull | 10.1037/bul0000017 | A | EST | personality heritability about .40, design-dependent |
| Turkheimer 2000 | 10.1111/1467-8721.00084 | A | EST | three laws; development is nonlinear and interactive |
| Chabris et al. 2015 | 10.1177/0963721415580430 | A | EST | traits depend on very many variants of very small effect |
| Nagel et al. 2018, Nat Genet | 10.1038/s41588-018-0151-7 | A | EST | 136 loci for one trait |
| Manolio et al. 2009, Nature | 10.1038/nature08494 | A | EST gap | missing heritability |
| Border et al. 2019, Am J Psychiatry | 10.1176/appi.ajp.2018.18070881 | A | UNS | candidate-gene and gene-by-environment findings did not replicate |

### 3.5 Development

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Baillargeon, Spelke & Wasserman 1985, Cognition | 10.1016/0010-0277(85)90008-3 | M | CON | object permanence evidence far earlier than Piaget's timing |
| Lourenço & Machado 1996, Psychol Rev | 10.1037/0033-295x.103.1.143 | A | CON | defence of Piaget; discrete domain-general stages remain contested |
| Groh et al. 2017, Child Dev Perspect | 10.1111/cdep.12213 | A | EST, modest | attachment–outcome links, with caveats |
| Fearon et al. 2010, Child Dev | 10.1111/j.1467-8624.2009.01405.x | A | EST, small | insecurity and externalising d = 0.31 |
| Pinquart, Feussner & Ahnert 2013 | 10.1080/14616734.2013.746257 | A | UNS for lifelong fixity | attachment stability r = .39; none beyond 15 years |
| Keller 2018, PNAS | 10.1073/pnas.1720325115 | A | CON | attachment theory reflects a Western dyadic model |
| Jeong et al. 2021, PLoS Med | 10.1371/journal.pmed.1003602 | A | EST, small–moderate | 102 trials: parenting interventions improve cognition, SMD 0.32 |
| Nelson et al. 2007, Science | 10.1126/science.1143921 | A | EST | sensitive periods under severe deprivation |
| Werker & Hensch 2015, Annu Rev Psychol | 10.1146/annurev-psych-010814-015104 | M | EST / CON | sensitive periods exist; hard critical periods contested |
| Hartshorne, Tenenbaum & Pinker 2018, Cognition | 10.1016/j.cognition.2018.04.007 | A | CON | grammar learning preserved to about 17 |
| Bruer 1999, The Myth of the First Three Years | book | S | UNS | "first three years determine outcome" |
| Sperry, Sperry & Miller 2019; Golinkoff et al. 2019, Child Dev | 10.1111/cdev.13072; 10.1111/cdev.13128 | A | CON | the "30-million-word gap" and its rebuttal |
| Lillard et al. 2013, Psychol Bull | 10.1037/a0029321 | A | UNS | evidence that pretend play is causally crucial is weak |

No direct test of "serve and return" as a specific mechanism was found; the search was not exhaustive.

### 3.6 Social cognition and culture

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Wellman, Cross & Watson 2001, Child Dev | 10.1111/1467-8624.00304 | A | EST | false-belief understanding emerges in the preschool years |
| Kulke et al. 2018, Psychol Sci | 10.1177/0956797617747090 | A | CON | implicit theory-of-mind paradigms mostly failed to replicate |
| Quesque & Rossetti 2020; Schaafsma et al. 2015 | 10.1177/1745691619896607; 10.1016/j.tics.2014.11.007 | A | CON | theory of mind is not one measurable construct |
| Mayer, Davis & Schoorman 1995, Acad Manage Rev | 10.5465/amr.1995.9508080335 | A | EST framework | trust depends on trustee, domain and risk |
| Boyd, Richerson & Henrich 2011, PNAS | 10.1073/pnas.1100290108 | A | EST | cumulative socially learned knowledge |
| Mesoudi, Whiten & Laland 2006, Behav Brain Sci | 10.1017/S0140525X06009083 | M | EST framework | culture shows variation, selection and inheritance |
| McSweeney 2002, Human Relations | 10.1177/0018726702551004 | A | CON | national-culture score vectors |
| Henrich, Heine & Norenzayan 2010, Behav Brain Sci | 10.1017/S0140525X0999152X | A | EST | Western samples are frequent outliers |
| Open Science Collaboration 2015, Science | 10.1126/science.aac4716 | A | EST | replication effects were about half the original size |

### 3.7 Aging, sex and gender

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Salthouse 2009; Rönnlund et al. 2005 | 10.1016/j.neurobiolaging.2008.09.023; 10.1037/0882-7974.20.1.3 | A | CON | onset of cognitive decline disputed |
| Schaie 1994, Am Psychol | 10.1037/0003-066x.49.4.304 | A | EST | ability-specific trajectories; cohort effects |
| Hartshorne & Germine 2015, Psychol Sci | 10.1177/0956797614567339 | A | EST | abilities peak anywhere from late teens to after 40 |
| Hyde 2005; Zell, Krizan & Teeter 2015, Am Psychol | 10.1037/0003-066X.60.6.581; 10.1037/a0038208 | A | EST | most sex differences are small (mean d = 0.21 across 106 meta-analyses) |
| Del Giudice, Booth & Irwing 2012, PLoS One | 10.1371/journal.pone.0029265 | A | CON | larger multivariate difference; interpretation disputed |
| Su, Rounds & Armstrong 2009, Psychol Bull | 10.1037/a0017364 | A | EST at group level; causes CON | things–people interests d = 0.93 |

---

## 4. Cognitive architectures, agent architectures, memory systems, planning

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Laird 2022, Introduction to Soar | arXiv 2205.03854 | F | ENG (author self-report) | about 50 ms decision cycle even with millions of memory items; gaps: language, commonsense, unguided bootstrapping |
| Anderson et al. 2004, An Integrated Theory of the Mind, Psychol Rev | 10.1037/0033-295X.111.4.1036 | F | EST for human-data fit | base-level learning equation yields power laws of forgetting and practice |
| Laird, Lebiere & Rosenbloom 2017, A Standard Model of the Mind, AI Magazine | 10.1609/aimag.v38i4.2744 | M | consensus | working memory, procedural and declarative memory, cognitive cycle |
| Kotseruba & Tsotsos 2020, 40 years of cognitive architectures | arXiv 1610.08602 | A | survey | 84 architectures |
| Franklin et al. 2014 (LIDA); Rosenbloom et al. 2016 (Sigma) | 10.1109/TAMD.2013.2277589; 10.1515/jagi-2016-0001 | M | weak | — |
| Soar 9.6.5 (BSD), jSoar (BSD-3), pyactr 0.3.3 (GPL-3.0), python_actr (MIT) | project repositories | F (release metadata) | — | maintained; no independent wall-clock benchmark found |
| Sumers, Yao, Narasimhan & Griffiths 2023, CoALA | arXiv 2309.02427 | F | conceptual | memory types and decision cycle for language agents; writing procedural memory is "significantly riskier" |
| Park et al. 2023, Generative Agents, UIST | arXiv 2304.03442 | F | ENG | 25 agents for 2 game days cost thousands of dollars; hallucinated embellishment; over-cooperation |
| Park et al. 2024 (retitled; v4 2026) | arXiv 2411.10109 | A | ENG, n = 1,052 | interview grounding improves accuracy; does not remove hyper-rationality in economic games |
| Packer et al. 2023, MemGPT | arXiv 2310.08560 | A | ENG | tiered context managed by the model |
| Wang et al. 2023, Voyager | arXiv 2305.16291 | A | ENG | skill library of code without weight updates |
| Shinn et al. 2023, Reflexion | arXiv 2303.11366 | A | ENG | verbal self-reflection in an episodic buffer |
| Altera 2024, Project Sid | arXiv 2411.00114 | F (partial) | ENG, industry preprint | concurrent modules with a bottleneck controller; hallucinations poison downstream behaviour |
| Piao et al. 2025, AgentSociety | arXiv 2502.08691 | F | ENG | over 10,000 agents via a cloud model; about 5 model calls per agent per round |
| Vezhnevets et al. 2023, Concordia | arXiv 2312.03664 | A | ENG | game-master pattern |
| Kaiya et al. 2023, Lyfe Agents | arXiv 2310.02172 | F (digits garbled; re-check) | ENG | about 50-fold cost reduction through hierarchical action selection and summarize-and-forget memory |
| Kirk, Wray, Lindes & Laird 2023, STARS | arXiv 2306.06770 | F | ENG, small domain | controller filtering model output: 77–94% against 35–66% |
| Wu et al. 2024, LLM-ACTR | arXiv 2408.09176 | F | weak | one binary task |
| Wray, Kirk & Laird 2025 | arXiv 2505.07087 | A | position | cognitive design patterns predict gaps in agent systems |
| Zhou et al. 2025, PIMMUR | arXiv 2509.18052 | A | ENG | audit: reported "emergent" social phenomena often vanish under methodological controls |
| Wu et al. 2025, social simulations require a boundary | arXiv 2506.19806 | A | position | language-model agents act as an "average persona" |
| Larooij & Törnberg 2025 | arXiv 2504.03274 | A | review | validation of generative agent-based models rests mostly on believability |
| Gutiérrez et al. 2024, 2025, HippoRAG 1 and 2 | arXiv 2405.14831; 2502.14802 | A; F | ENG | graph retrieval wins multi-hop, loses simple factual questions; graph indexing costs far more |
| Edge et al. 2024, GraphRAG | arXiv 2404.16130 | A | ENG | helps corpus-level questions |
| Rasmussen et al. 2025, Zep | arXiv 2501.13956 | F | ENG, vendor | temporal graph: 71.2% against 60.2% full-context on one benchmark; worse on one question type |
| Chhikara et al. 2025, Mem0 | arXiv 2504.19413 | F | ENG, vendor, disputed | full context 72.9 against 66.9–68.4 for the memory system; memory wins on latency |
| Maharana et al. 2024, LoCoMo; Wu et al. 2024, LongMemEval | arXiv 2402.17753; 2410.10813 | A; F | ENG | long-memory benchmarks; large gap between oracle retrieval and full history |
| Jiang et al. 2026, Anatomy of Agentic Memory | arXiv 2602.19320 | A | ENG | memory benchmarks are under-scaled and judge-sensitive |
| Kambhampati et al. 2024, LLM-Modulo, ICML | arXiv 2402.01817 | A | position | model as proposer, external verifier as judge |
| Valmeekam, Stechly & Kambhampati 2024 | arXiv 2409.13373 | F | ENG | ordinary models under 5% on obfuscated planning; classical planner 100% in about 0.3 s |
| Corrêa, Pereira & Seipp 2025 | arXiv 2511.09378 | A | ENG | frontier reasoning models rival planners; older small models solve none |
| Goyal et al. 2021, shared global workspace | arXiv 2103.01197 | A | ENG | bandwidth-limited shared channel between modules |
| Cemri et al. 2025, Why do multi-agent systems fail? | arXiv 2503.13657 | F | ENG | 41–86.7% failure rates across 7 frameworks |
| Kim et al. 2025, scaling agent systems | arXiv 2512.08296 | F | ENG | independent agents amplify errors 17.2-fold; multi-agent hurts sequential planning |
| Tran & Kiela 2026 | arXiv 2604.02460 | A | ENG | single agent matches or beats multi-agent at equal token budget |
| Wang et al. 2024; Smit et al. 2023 | arXiv 2402.18272; 2311.17371 | A | ENG | debate does not reliably beat a strong single agent |

---

## 5. Individuality, adaptation, learning, measurement

| Source | Locator | Check | Status | Finding |
|---|---|---|---|---|
| Serapio-García et al. 2025, Nat Mach Intell | 10.1038/s42256-025-01115-6 | A | ENG | personality measurement in language models; detail from memory |
| Sühr et al. 2023; Gupta et al. 2023 | arXiv 2311.05297; 2309.08163 | A | ENG | personality questionnaires are not valid or robust for language models |
| Han et al. 2025, The Personality Illusion | arXiv 2509.03730 | A | ENG | persona injection changes self-reports, not behaviour |
| Li et al. 2024, instruction instability, COLM | arXiv 2402.10962 | A | ENG | drift within 8 rounds |
| Luz de Araujo et al. 2025 | arXiv 2512.12775 | A | ENG | persona fidelity decays over 100+ rounds |
| Choi et al. 2024 | arXiv 2412.00804 | A | weak | larger models drift more |
| Cheng, Piccardi & Yang 2023, CoMPosT | arXiv 2310.11501 | A (title, venue) | ENG | caricature measure for simulated personas |
| Wang, Morgenstern & Dickerson 2025, Nat Mach Intell | 10.1038/s42256-025-00986-z | A | ENG, strong | language models misportray and flatten identity groups |
| Gao et al. 2025, PNAS | 10.1073/pnas.2501660122 | A | ENG | models fail to reproduce human behaviour distributions in one game |
| Bisbee et al. 2024, Political Analysis | 10.1017/pan.2024.5 | M | ENG | synthetic survey data; findings from memory |
| Xiao et al. 2026, persona collapse | arXiv 2604.24698 | A | ENG, recent | collapse in all eight models tested; persona fine-tuning narrows the population further |
| Xu et al. 2026; Chen et al. 2026 | arXiv 2606.05985; 2604.18005 | A | ENG, recent | interaction and dense communication erode diversity |
| Chen et al. 2025, Persona Vectors; Lu et al. 2026 | arXiv 2507.21509; 2601.10387 | A | ENG | trait directions in activation space can be monitored and steered |
| Turner et al. 2023; Panickssery et al. 2023 | arXiv 2308.10248; 2312.06681 | A | ENG | activation steering works without weight changes |
| Tan et al. 2024, steering reliability | arXiv 2407.12404 | A | ENG | steering is unreliable across inputs |
| Hu et al. 2021, LoRA; Dettmers et al. 2023, QLoRA | arXiv 2106.09685; 2305.14314 | A | ENG | low-rank adapters on a frozen base |
| Sheng et al. 2023, S-LoRA; Chen et al. 2023, Punica | arXiv 2311.03285; 2310.18547 | A | ENG, GPU only | thousands of adapters on one base |
| Tan et al. 2024, OPPU; Tan, Liu & Jiang 2024, Per-Pcs | arXiv 2402.04401; 2406.10471 | A | ENG | one adapter per user beats prompt personalization on a benchmark |
| Biderman et al. 2024, LoRA learns less and forgets less | arXiv 2405.09673 | A | ENG | — |
| Shuttleworth et al. 2024 | arXiv 2410.21228 | A | ENG | adapter damage accumulates under sequential training |
| Kirkpatrick et al. 2017, PNAS; Rolnick et al. 2019 | 10.1073/pnas.1611835114; arXiv 1811.11682 | M/A | ENG | elastic weight consolidation; replay |
| Meng et al. 2022 (ROME, MEMIT); Gupta, Rao & Anumanchipalli 2024 | arXiv 2202.05262; 2210.07229; 2401.07453 | A | ENG | weight editing; sequential edits cause gradual then abrupt forgetting |
| Dohare et al. 2024, Nature | 10.1038/s41586-024-07711-7 | M | ENG | loss of plasticity; from memory |
| Zhao et al. 2023, ExpeL; Wang et al. 2024, Agent Workflow Memory; Zhou et al. 2025, Memento | arXiv 2308.10144; 2409.07429; 2508.16153 | A | ENG | learning from stored experience without weight updates, with out-of-distribution gains |
| Xiong et al. 2025; Zheng et al. 2025 | arXiv 2505.16067; 2505.11942 | A | ENG | stored errors propagate; plain replay is of limited use |
| Lampinen et al. 2025 | arXiv 2505.00661 | A | ENG | in-context learning generalizes some inferences better than fine-tuning |
| Zhang et al. 2024, GSM1k; Mirzadeh et al. 2024 | arXiv 2405.00332; 2410.05229 | A | ENG | fresh test items expose overfitting to benchmarks |
| Polo et al. 2024; Lalor, Wu & Yu 2016 | arXiv 2402.14992; 10.18653/v1/d16-1062 | A/M | ENG | item-response-theory evaluation |
| Kosinski 2024, PNAS | 10.1073/pnas.2405460121 | A | CON | large models pass many false-belief items |
| Ullman 2023; Shapira et al. 2023 | arXiv 2302.08399; 2305.14763 | A | ENG | trivial alterations break that performance |
| Strachan et al. 2024, Nat Hum Behav | 10.1038/s41562-024-01882-z | M | — | not read |
| Kim et al. 2023, FANToM; Xu et al. 2024, OpenToM | arXiv 2310.15421; 2402.06044 | A | ENG | models far below humans on conversational theory-of-mind tests |
| Sarangi & Salam 2025; Trott et al. 2026 | arXiv 2507.15788; 2602.16085 | A | ENG | small and open-weight models: no transfer; only a third show sensitivity to knowledge states |
| Xiong et al. 2024, ICLR | arXiv 2306.13063 | A | ENG | stated confidence is overconfident |
| Zhang et al. 2026, COREA; Li et al. 2025, ConfTuner | arXiv 2603.03752; 2508.18847 | A | ENG | small-model confidence needs dedicated training to be usable |
| Warstadt et al. 2023; Hu et al. 2024; Charpentier et al. 2025, BabyLM | arXiv 2504.08165; 2412.05149; ACL anthology 2025.babylm-main.28 | A; A; F | ENG | models trained on 10–100 million words reach grammatical competence; curriculum learning largely unsuccessful |
| Stanley & Miikkulainen 2002; Stanley et al. 2019 | 10.1162/106365602320169811; 10.1038/s42256-018-0006-z | M | ENG | neuroevolution |
| Jaderberg et al. 2017; Mouret & Clune 2015 | arXiv 1711.09846; 1504.04909 | A | ENG | population-based training; diversity needs explicit niches |
| Akiba et al. 2025, Nat Mach Intell; Yadav et al. 2023 | 10.1038/s42256-024-00975-8; arXiv 2306.01708 | A | ENG | evolutionary model merging; naive merging interferes |
| Kumaresan 2026 | arXiv 2605.11153 | A | weak, negative | evolutionary adapter mixtures help only when pre-aligned; inheritance test inconclusive |

---

## 6. CPU feasibility

| Source | Locator | Check | Finding |
|---|---|---|---|
| llama.cpp server documentation | github.com/ggml-org/llama.cpp, tools/server/README.md | F | slots, continuous batching, prompt cache, slot save/restore, per-request adapters (not batched together), schema-constrained output, embeddings, seed with batch-size caveat |
| llama.cpp per-request adapter change | pull request 10994 | F | merged 2025-01-02 |
| llama.cpp training example | examples/training/README.md | F | functional for limited setups; work in progress |
| OpenVINO GenAI; mistral.rs; llamafile; BitNet | project repositories and model card | F | licences and features as stated in `docs/CPU_BENCHMARK_PLAN.md` |
| ONNX Runtime GenAI | project README | S | — |
| Model cards: Qwen3-4B, Qwen3.5-4B, Gemma 4, Gemma 3/3n, Phi-4-mini, SmolLM3, Llama 3.2, Granite 4.0 micro, Ministral 3, Aya Expanse, Sarvam-1 | huggingface.co and vendor pages | F | parameters, licences, context, language lists; none but Sarvam-1 names Tamil |
| Sarvam-1 Tamil results | sarvam.ai/blogs/sarvam-1 | F (vendor-reported) | Tamil benchmark figures |
| Quantization study on an 8B model | arXiv 2601.14277 | F | quality by bit width; speeds on a two-socket Xeon 8488C |
| Lee et al. 2025, IJCAI | arXiv 2409.11055 | A | smaller models lose more at 4-bit |
| Quantization damage study | arXiv 2610.04403 | A | parameter count predicts damage; validate per file |
| CPU speed reports | geerlingguy/ai-benchmarks; Leaseweb blog 2026-04; Google LiteRT-LM model page; llama.cpp discussion 3167 | F | figures in `docs/CPU_BENCHMARK_PLAN.md` §2.3 |
| Lenovo Press LP2179 | lenovopress.lenovo.com | F (vendor note) | adapter training on Xeon CPUs |
| Embedding models: EmbeddingGemma, bge-m3, Intel fast-embedding post | huggingface.co | F | sizes, dimensions, CPU latency for one family |
| multilingual-e5-small; all-MiniLM-L6-v2 | huggingface.co | S / not re-checked | — |
| Storage: sqlite-vec, LanceDB, Dolt | project repositories | F | maturity and licences |
| Kùzu archived | The Register, 2025-10-14 | S | do not adopt |
| SQLite backup and full-text features; Postgres vector extension; sandbox tools other than Firecracker | — | not re-checked this session | background knowledge only |

Not found, despite searching: CPU throughput against number of parallel slots; x86 figures for the newest 4B models in llama.cpp; saved-slot file sizes; independent Tamil evaluation of small models; peer-reviewed CPU adapter-training benchmarks; modern wall-clock figures for Soar or ACT-R.

---

## 7. Sources for capabilities the master document does not cover

All **M** unless marked. Used in `docs/reviews/PHASE0_ARCHITECT_REVIEW.md` §3.

| Capability | Source | Locator |
|---|---|---|
| Habit formation | Wood & Rünger 2016, Annu Rev Psychol | 10.1146/annurev-psych-122414-033417 |
| Motor skill learning | Wolpert, Diedrichsen & Flanagan 2011, Nat Rev Neurosci | 10.1038/nrn3112 |
| Habituation | Rankin et al. 2009 | 10.1016/j.nlm.2008.09.012 |
| Time perception | Buhusi & Meck 2005, Nat Rev Neurosci | 10.1038/nrn1764 |
| Mind-wandering | Christoff et al. 2016; Killingsworth & Gilbert 2010 | 10.1038/nrn.2016.113; 10.1126/science.1192439 |
| Boredom | Eastwood et al. 2012 | 10.1177/1745691612456044 |
| Cognitive biases | Tversky & Kahneman 1974, Science | 10.1126/science.185.4157.1124 |
| Confabulation, limited introspection | Nisbett & Wilson 1977, Psychol Rev | original DOI not confirmed |
| Psychopathology | Kessler et al. 2005 | 10.1001/archpsyc.62.6.593 |
| Neurodiversity | Zeidan et al. 2022 | 10.1002/aur.2696 |
| Grief and loss | Bonanno 2004 | 10.1037/0003-066x.59.1.20 |
| Mortality awareness | Burke, Martens & Faucher 2010 (A) | 10.1177/1088868309352321 |
| Puberty | Blakemore, Burnett & Dahl 2010 | 10.1002/hbm.21052 |
| Gut microbiome | Cryan et al. 2019, Physiol Rev | 10.1152/physrev.00018.2018 |
| Pair-bonding and mate choice | Fletcher et al. 2015 | 10.1177/1745691614561683 |
| Moral emotions | Tangney, Stuewig & Mashek 2007 | 10.1146/annurev.psych.56.091103.070145 |
| Lying | Evans & Lee 2013 | 10.1037/a0031409 |
| Gossip | Dunbar 2004 | 10.1037/1089-2680.8.2.100 |
| Prestige and dominance | Henrich & Gil-White 2001 | 10.1016/s1090-5138(00)00071-4 |
| Shared intentionality | Tomasello et al. 2005 | 10.1017/s0140525x05000129 |
| Over-imitation | Lyons, Young & Keil 2007 | 10.1073/pnas.0704452104 |
| Cumulative culture | Tennie, Call & Tomasello 2009 | 10.1098/rstb.2009.0052 |
| Self-recognition | Amsterdam 1972 | 10.1002/dev.420050403 |
| Inner speech | Alderson-Day & Fernyhough 2015 | 10.1037/bul0000021 |
| Loneliness | Holt-Lunstad, Smith & Layton 2010 | 10.1371/journal.pmed.1000316 |
| Pain affect | Rainville et al. 1997, Science | 10.1126/science.277.5328.968 |
| Sickness behaviour | Dantzer et al. 2008 | 10.1038/nrn2297 |
| Stress and allostatic load | McEwen 1998 | 10.1056/NEJM199801153380307 |
| Natural pedagogy | Csibra & Gergely 2009 | 10.1016/j.tics.2009.01.005 |
| Tool use | Vaesen 2012 | 10.1017/s0140525x11001452 |
| Sense of agency | Haggard 2017 | 10.1038/nrn.2017.14 |
| Core number systems | Feigenson, Dehaene & Spelke 2004 | 10.1016/j.tics.2004.05.002 |
| Sleep-dependent consolidation | Diekelmann & Born 2010 | 10.1038/nrn2762 |
| Ego depletion (do not model) | Hagger et al. 2016 (A); Dang et al. 2021 (A) | 10.1177/1745691616652873; 10.1177/1948550619887702 |

---

## 8. Open items for the next pass

1. Done 2026-11-30: ACT-R verified from an archived copy; the three metadata-only master references read at abstract level.
2. Read in full every source marked **M** that an ADR relies on.
3. Spot-check extracted numbers from sources marked **F** in §4.
4. Search specifically for direct tests of responsive-interaction mechanisms and for Tamil evaluations of small models.
5. Assign an independent reviewer to this register.
6. Refresh at each gate (master §25.3).
