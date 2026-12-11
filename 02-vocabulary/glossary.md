# TOGAF Vocabulary Glossary

<!--
Maintained by the vocabulary-coach agent.
Verify TOGAF definitions against the local C220 PDFs (see CLAUDE.md).
Rules: alphabetical by term within each letter section; one entry per term; update an existing entry instead of duplicating.
Entry format: see .claude/agents/vocabulary-coach.md
-->

**Total terms:** 10  ·  **Last updated:** 2026-12-11

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [X](#x) · [Y](#y) · [Z](#z) · [0-9](#0-9)

## A

### Architecture Abstraction (Abstraction Levels)
- **Category:** togaf-term
- **Pronunciation:** /AR-ki-tek-cher ab-STRAK-shun/ — "ar-ki-tek-cher ab-strak-shun"
- **Plain meaning:** Making simple views of a system, keeping only the details that matter for a discussion or decision. TOGAF uses four levels, from very general to very detailed.
- **In TOGAF:** Part 0, 3.7: "A process or technique for creating simplified views of a system-of-interest…". Four levels that cross all four domains (Business, Data, Application, Technology): **Contextual = Why** (3.7.1: goals, drivers, scope) → **Conceptual = What** (3.7.2: requirements, service models; also called service or behavior abstraction) → **Logical = How** (3.7.3: kinds of components, "implementation-independent") → **Physical = With what** (3.7.4: real physical components). The Standard notes that why/what/how here have "no connection to their use in the Zachman® Enterprise Architecture Framework."
- **Example:** Which abstraction level is "implementation-independent" and answers *how* to structure the functionality? (Answer: Logical.)
- **Don't confuse with:** *Architecture levels* Strategic / Segment / Capability (these are about breadth and time, not abstraction); *Contextual vs Conceptual* (Why vs What). Order memory trick: "**C**an **C**ats **L**ike **P**izza?" = Contextual, Conceptual, Logical, Physical.
- **Word family:** abstract / abstraction / abstracted
- **Added:** 2026-12-08 · **Mastery:** learning

## B

## C

### Capability
- **Category:** togaf-term
- **Pronunciation:** /kay-puh-BIL-i-tee/ — "kay-puh-bil-i-tee" (stress on "BIL")
- **Plain meaning:** An ability — something a person, team, or company *can do*.
- **In TOGAF:** Ch. 4 Definitions, 4.33: "An ability that an organization, person, or system possesses." This is the general meaning. For Business Architecture, TOGAF uses the narrower term *Business Capability* (4.28: "A particular ability that a business may possess or exchange to achieve a specific purpose").
- **Example:** Which architecture level describes how the enterprise will support one particular *capability*? (Answer: Capability Architecture.)
- **Example (everyday):** Our new phone has the *capability* to translate speech in real time.
- **Don't confuse with:** *capacity* (how much you can do — volume, size); *Architecture Capability* (the EA team's own ability to do architecture work — set up in the Preliminary Phase); *Business Capability* (an ability of the business, shown on a capability map).
- **Word family:** capable / capability / capabilities / incapable
- **Added:** 2026-12-08 · **Mastery:** learning

### Capability Architecture
- **Category:** togaf-term
- **Pronunciation:** /kay-puh-BIL-i-tee AR-ki-tek-cher/ — "kay-puh-bil-i-tee ar-ki-tek-cher"
- **Plain meaning:** The most detailed of the three levels of architecture. It shows how the enterprise will get or support *one* specific ability, usually through a project or a set of changes.
- **In TOGAF:** One of the three *levels* of the Architecture Landscape: Strategic → Segment → Capability (most detailed). Definition 4.34: "An architecture that describes the abilities that an enterprise possesses." Architecture Content 7.2: it shows "in a more detailed fashion how the enterprise can support a particular unit of capability." Applying the ADM 3.2: it organizes change activity and roadmaps "realizing capability increments" (a *capability increment* = one piece that delivers value; 4.35).
- **Example:** The architect developed a *Capability Architecture* for "online customer self-service", to guide the project that delivers this ability.
- **Don't confuse with:** *Strategic Architecture* (whole enterprise, long-term, executive level); *Segment Architecture* (one area of the enterprise, program or portfolio level); *Architecture Capability* (same words in reverse order — the EA team's ability to do architecture, Preliminary Phase); *Business Capability / capability map* (a list or model of business abilities, a Business Architecture technique — not a level).
- **Word family:** capability / capability increment / capability architecture
- **Added:** 2026-12-08 · **Mastery:** new

### Contextual
- **Category:** exam-english
- **Pronunciation:** /kon-TEKS-choo-ul/ — "kon-teks-choo-ul" (stress on "TEKS")
- **Plain meaning:** About the *context* — the situation, background, and reasons around something. Normal English, a bit formal or academic.
- **In TOGAF:** Name of the first and highest of the four abstraction levels (Part 0, 3.7.1 Contextual Abstraction Level). It answers **Why**: it is "focused on understanding the environment in which an enterprise operates and the context in which architecture work is planned and executed", and covers "why an enterprise undertakes architecture work, what is the scope of work, and the motivation in terms of goals, drivers, and objectives." You understand the situation *before* you design anything.
- **Example:** At the *contextual* level, the architect confirms the business goals, drivers, and scope of the architecture work.
- **Example (everyday):** The joke was funny only in context; without the *contextual* information, nobody laughed.
- **Don't confuse with:** *Conceptual* (3.7.2, the second level — **What**: requirements and services). Memory trick: con-**TEXT**-ual = the background "text" around the work (Why); con-**CEPT**-ual = the "concept" or idea of what is needed (What).
- **Word family:** context / contextual / contextually / contextualize
- **Added:** 2026-12-08 · **Mastery:** new

## D

## E

### Enterprise Metamodel
- **Category:** togaf-term
- **Pronunciation:** /EN-ter-prize MET-uh-mod-ul/ — "en-ter-prize met-uh-mod-ul"
- **Plain meaning:** The list of *types of things* an enterprise will describe in its architecture (for example Actor, Role, Business Service, Data Entity), plus the allowed links between those types. It is the "grammar" for all the architecture models.
- **In TOGAF:** Part 0, 3.11.3: it "defines the types of entity to appear in the models that describe the enterprise, together with the relationships between these entities." Example from 3.11.3: the type is *Role*; instances are Teller, Pilot, Manager. Value: a starter set of things to model, a completeness-check for any modeling language, and it helps ensure "Consistency, Completeness, Traceability". Defined in the **Preliminary Phase** together with the Content Framework (3.11.1); it is part of the Organization-Specific Architecture Framework (3.11.4). Part 4 Ch. 2 gives the TOGAF Enterprise Metamodel: entities (Table 2-1), attributes (Table 2-2), relationships (Table 2-3). You can remove or add entities to fit your organization (2.2). TOGAF does **not** force a notation (ArchiMate, BPMN, UML are all fine).
- **Example:** In which ADM phase does the enterprise define its Enterprise Metamodel and Content Framework? (Answer: Preliminary Phase.)
- **Don't confuse with:** *Content Framework* (how to *categorize and structure* the work products — catalogs, matrices, diagrams, by ADM phase) vs *Enterprise Metamodel* (which *entity types and relationships* exist). *Architecture Repository* (where the content is *stored*). *Model* (a real description of your enterprise — the instances).
- **Word family:** metamodel / metamodel entity / Core Enterprise Metamodel / Organization-Specific Metamodel
- **Added:** 2026-12-08 · **Mastery:** learning

### Entity (Metamodel Entity)
- **Category:** togaf-term
- **Pronunciation:** /EN-ti-tee/ — "en-ti-tee" (stress on "EN")
- **Plain meaning:** A *type* of thing you keep information about. In normal English, "entity" means "a thing that exists on its own" (a company, a person, a system).
- **In TOGAF:** A *metamodel entity* is one box type in the Enterprise Metamodel, e.g. Actor, Role, Business Service, Application Service, Logical Application Component, Data Entity, Technology Service (Part 4, Table 2-1). Each artifact lists its entities: "The Organization/Actor catalog contains the following metamodel entities: Organization Unit, Actor, Location" (Part 4, 3.6.4.1). Building blocks also have a type from the metamodel (Part 4, 5.2.2).
- **Example:** The Application Portfolio catalog contains which metamodel entities? (Answer: Application Service, Logical Application Component, Physical Application Component.)
- **Example (everyday):** The bank and its online shop are separate legal *entities*, so they pay tax separately.
- **Don't confuse with:** *Data Entity* (one specific entity type: "data that is recognized by the business as a distinct concept" — Phase C Data); *instance* (one real example of a type, e.g. "Teller" is an instance of the entity Role).
- **Word family:** entity / entities / metamodel entity / Data Entity
- **Added:** 2026-12-08 · **Mastery:** learning

## F

## G

## H

### Holistic
- **Category:** exam-english
- **Pronunciation:** /hoh-LIS-tik/ — "hoh-lis-tik" (stress on "LIS")
- **Plain meaning:** Looking at the whole thing, and how all the parts work together, not just one part alone.
- **In TOGAF:** No special TOGAF definition. In "single or holistic consideration of architecture domains", *single* = look at one domain alone (for example, only Technology). *Holistic* = look at all four domains together (Business, Data, Application, Technology) and how they affect each other. A change in one domain usually affects the others. The phrase "single or holistic consideration of architecture domains" comes from the Udemy course slide (Architecture Domains – Introduction), not from the Standard. The Standard uses "holistic" in its normal meaning, e.g. Definition 4.27 Business Architecture: "A representation of holistic, multi-dimensional business views…"; Architecture Content 1.3: "the holistic architecture view of the enterprise".
- **Example:** A *holistic* view of the enterprise considers Business, Data, Application, and Technology Architecture together, not each domain in isolation.
- **Example (everyday):** The doctor took a *holistic* approach: she asked about my sleep, food, and stress, not only my headache.
- **Don't confuse with:** *single / isolated* (one part only — the opposite); *comprehensive* (covers every detail — close, but "holistic" stresses how the parts *connect*); *holy* (religious — not related).
- **Word family:** holistic / holistically / holism
- **Added:** 2026-12-08 · **Mastery:** new

## I

## J

## K

## L

## M

### Metamodel
- **Category:** togaf-term
- **Pronunciation:** /MET-uh-mod-ul/ — "met-uh-mod-ul" (stress on "MET")
- **Plain meaning:** A model of models. "Meta-" means "about itself / one level above". A metamodel says which *kinds* of things may appear in your models and how they may connect — like a form template (metamodel) and the filled-in forms (models), or grammar (metamodel) and sentences (models).
- **In TOGAF:** Ch. 4 Definitions, 4.55: "A model that describes the entities used in building an Architecture Description, their characteristics, and the key relationships between those entities." Entities = types of thing; characteristics = attributes; relationships = links (e.g. "Actor performs Role", Part 4, 3.6.4.13). In TOGAF it is usually called the *Enterprise Metamodel* (see that entry).
- **Example:** A metamodel describes the entities used in an Architecture Description, their characteristics, and the key ______ between them. (Answer: relationships.)
- **Example (everyday):** A database schema is like a metamodel: it says a "Customer" table has a name and email; the rows are the real customers.
- **Don't confuse with:** *Model* (describes real things, e.g. "Jing is a Job Seeker"); *metadata* (4.54: "Data about data" — describes data, not model types); *meta-model* / *meta model* (same word, different spelling — the Standard writes "metamodel").
- **Word family:** model / modeling / metamodel / metadata / meta-
- **Added:** 2026-12-08 · **Mastery:** learning

## N

## O

## P

### Pertain (pertain to)
- **Category:** formal-english
- **Pronunciation:** /per-TAYN/ — "per-tayn" (stress on "TAYN", rhymes with "rain")
- **Plain meaning:** To be about something, or to be connected with it. "X pertains to Y" = "X is about Y" or "X has to do with Y".
- **In TOGAF:** — (no special TOGAF meaning). The word appears in the Standard. Part 0, 4.37 Concern (the Note): "Concerns may pertain to any aspect of the system's functioning, development, or operation…" (the same text is in Part 4, 3.1 Basic Concepts). Part 1, 6.5.2.3 Data Governance (Phase C): "Structure: this dimension pertains to whether the enterprise has the necessary organizational structure…"
- **Example:** "Concerns may *pertain to* any aspect of the system's functioning, development, or operation" (Part 0, 4.37). Plain version: a concern can be about any part of how the system works, is built, or is run.
- **Example (everyday):** Please send me only the emails that *pertain to* the Toronto project.
- **Translation trap:** Google Translate gives "belong to" (in Chinese, a word for ownership or membership). That is wrong here. A concern about security does not *belong to* security, and security does not own it. The concern is *about* security. "Pertain to" means a **topic link** (is about / is relevant to), not **ownership** or **being a member** of a group.
- **Register:** formal (reports, standards, policies, legal text). In casual speech say "be about", "have to do with", or "relate to".
- **Common patterns:** "pertain **to** sth" (always with *to*); "X pertains to whether…" (Part 1 style); "matters / documents / issues **pertaining to** sth"; "pertinent" (adjective = relevant). ✗ "pertain sth" (no object without *to*); ✗ "pertain with / pertain on"; ✗ "is pertained to" (not used in the passive).
- **Use it in your writing:** "This section summarizes the risks pertaining to the data migration in Phase F."
- **Don't confuse with:** *belong to* (ownership or membership: "this laptop belongs to Jing"); *relate to* (near-synonym, less formal, and can also mean "feel connected to a person or idea"); *apply to* (a rule *applies to* someone = they must follow it; "pertain to" only says the topic is linked, not that a rule must be followed).
- **Word family:** pertain / pertaining (to) / pertinent / pertinence / impertinent (= rude — a different meaning!)
- **Added:** 2026-12-11 · **Mastery:** new

## Q

## R

## S

### Synergy (Synergies)
- **Category:** exam-english
- **Pronunciation:** /SIN-er-jee/ — "sin-er-jee" (stress on "SIN")
- **Plain meaning:** When two or more parts work together, the total result is bigger than if each part worked alone ("1 + 1 = 3"). Often means shared work, shared systems, or savings.
- **In TOGAF:** No special TOGAF definition. It names one benefit of EA. Part 0, 1.1 Executive Overview: EA enables "an integrated strategy which permits the closest possible synergies across the enterprise and beyond". The Udemy slide "Enterprise Architecture – Purpose (1/2)" (marked Exam) shortens it to "Enables an integrated strategy with synergies across the enterprise and beyond". Plain version: one joined-up plan where all parts of the organization (*across the enterprise*) and partners and suppliers outside it (*and beyond*) work together. Also in Part 4, 3.6.4.2 (Driver/Goal/Objective catalog helps "identify synergies across the organization", e.g. several units with similar objectives) and in the course's architecture-level slides ("Identify synergies", "Identify project synergies").
- **Example:** Which is a purpose of Enterprise Architecture? (Answer: It enables an integrated strategy with *synergies* across the enterprise and beyond.)
- **Example (everyday):** Two departments share one customer database, so both work better and the company pays for only one system — that is a *synergy*. After a merger, managers talk about "merger *synergies*" (savings from combining).
- **Don't confuse with:** *energy* (power to do work — not related); *integration* (joining parts so they connect — the *method*; synergy is the extra *result*); *alignment* (parts point toward the same goal — needed for synergy, but not the same).
- **Word family:** synergy / synergies (plural — the exam wording is "synergies across the enterprise and beyond") / synergistic / synergize
- **Added:** 2026-12-10 · **Mastery:** learning

## T

## U

## V

## W

## X

## Y

## Z

## 0-9
