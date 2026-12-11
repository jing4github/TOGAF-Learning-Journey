# TOGAF Vocabulary Glossary

<!--
Maintained by the vocabulary-coach agent.
Verify TOGAF definitions against the local C220 PDFs (see CLAUDE.md).
Rules: alphabetical by term within each letter section; one entry per term; update an existing entry instead of duplicating.
Entry format: see .claude/agents/vocabulary-coach.md
-->

**Total terms:** 26  ·  **Last updated:** 2026-12-11

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [X](#x) · [Y](#y) · [Z](#z) · [0-9](#0-9)

## A

### Allay (allay concerns)
- **Category:** formal-english
- **Pronunciation:** /uh-LAY/ — "uh-lay" (stress on "LAY", rhymes with "delay")
- **Plain meaning:** To make a worry, fear, or doubt smaller or calmer. "Allay concerns" = help people feel less worried.
- **In TOGAF:** — (no special TOGAF meaning). It explains *why* we create views. Part 0, 3.16 Architecture Views and Viewpoints: "The ability to create specific 'views' of parts of a complex architecture is fundamental in being able to communicate with and allay concerns of stakeholders or groups of stakeholders."
- **Example:** "…fundamental in being able to communicate with and allay concerns of stakeholders" (Part 0, 3.16). Plain version: views help us talk to stakeholders and make them less worried.
- **Example (everyday):** The doctor *allayed* my fears: the test result was normal.
- **Translation trap:** Dictionaries give "relieve / reduce / calm". "Reduce" is too general (you reduce cost, not "allay cost"). *Allay* is only used for **feelings**: worries, fears, doubts, suspicion. Also, it means *make smaller*, not always *remove completely*. Note: in Part 0, 3.16 the word "concerns" has its normal meaning (worries); in 4.37 *Concern* is a defined term (an interest). TOGAF mixes the two senses here.
- **Register:** formal / written. In casual speech say "calm", "ease", or "put someone's mind at rest".
- **Common patterns:** "allay **concerns / fears / doubts / suspicion**"; "allay sb's fears **about** sth"; "help (to) allay concerns". ✗ "allay a problem / allay cost" (only feelings); ✗ "allay sb" (you allay the *worry*, not the person).
- **Use it in your writing:** "The AI Usage Cost Control view, with a provider hard cap as a stop-loss, should allay Finance's concerns about unpredictable usage costs."
- **Don't confuse with:** *ally* (a friend or partner country — different word, "AL-eye"); *alleviate* (make pain or a problem less — works for problems too, not only feelings); *address* (deal with a concern — what a view does; you can address a concern without making anyone less worried).
- **Word family:** allay / allayed / allaying
- **Added:** 2026-12-11 · **Mastery:** new

### Architecture Abstraction (Abstraction Levels)
- **Category:** togaf-term
- **Pronunciation:** /AR-ki-tek-cher ab-STRAK-shun/ — "ar-ki-tek-cher ab-strak-shun"
- **Plain meaning:** Making simple views of a system, keeping only the details that matter for a discussion or decision. TOGAF uses four levels, from very general to very detailed.
- **In TOGAF:** Part 0, 3.7: "A process or technique for creating simplified views of a system-of-interest…". Four levels that cross all four domains (Business, Data, Application, Technology): **Contextual = Why** (3.7.1: goals, drivers, scope) → **Conceptual = What** (3.7.2: requirements, service models; also called service or behavior abstraction) → **Logical = How** (3.7.3: kinds of components, "implementation-independent") → **Physical = With what** (3.7.4: real physical components). The Standard notes that why/what/how here have "no connection to their use in the Zachman® Enterprise Architecture Framework."
- **Example:** Which abstraction level is "implementation-independent" and answers *how* to structure the functionality? (Answer: Logical.)
- **Don't confuse with:** *Architecture levels* Strategic / Segment / Capability (these are about breadth and time, not abstraction); *Contextual vs Conceptual* (Why vs What). Order memory trick: "**C**an **C**ats **L**ike **P**izza?" = Contextual, Conceptual, Logical, Physical.
- **Word family:** abstract / abstraction / abstracted
- **Added:** 2026-12-08 · **Mastery:** learning

### Architecture View (View)
- **Category:** togaf-term
- **Pronunciation:** /AR-ki-tek-cher VYOO/ — "ar-ki-tek-cher vyoo"
- **Plain meaning:** The actual picture or document that shows one part of the architecture to a stakeholder, so they can see that their worries are handled. It is *what you see*.
- **In TOGAF:** Part 0, 4.20: "A representation of a system from the perspective of a related set of concerns." Part 4, 3.1: it "consists of one or more architecture models of the system"; it is "what you see" and "is always specific to the architecture for which it is created". "Every architecture view has an associated architecture viewpoint that describes it, at least implicitly." In the ISO/IEC/IEEE 42010 model: a View **addresses** Concerns and is **governed by** exactly one Viewpoint. "View" alone is a synonym.
- **Example:** Part 4, 3.1.1: The Open Group's real diagram of its US/UK sites and business functions (Figure 3-2) is the *view*; Table 3-1 (stakeholders, concerns, modeling technique) is the viewpoint behind it.
- **Don't confuse with:** *Architecture Viewpoint* — viewpoint = the generic, reusable template/rules ("where you look from"); view = the specific, filled-in result for one architecture ("what you see"). One viewpoint governs many views; each view has one viewpoint. *Architecture Model* — a view is made of one or more models (a view picks parts of models for a stakeholder). **Keyword trick:** "A *representation* of…" → View; "A *specification* of the conventions…" → Viewpoint. "*incorporates* models" → View (contains); "*references* model kinds" → Viewpoint (points to). A diagram made for a stakeholder (e.g. the CFO) is always a view.
- **Word family:** view / viewpoint / viewer / Taxonomy of Architecture Views (4.80)
- **Added:** 2026-12-11 · **Mastery:** new

### Architecture Viewpoint (Viewpoint)
- **Category:** togaf-term
- **Pronunciation:** /AR-ki-tek-cher VYOO-poynt/ — "ar-ki-tek-cher vyoo-poynt" (stress on "VYOO")
- **Plain meaning:** The template and rules for making one *kind* of view: who it is for, which concerns it covers, and which modeling technique to use. It is *where you look from*, not the picture itself.
- **In TOGAF:** Part 0, 4.21: "A specification of the conventions for a particular kind of architecture view." Note: it is "the definition or schema for that kind of architecture view" and "establishes the conventions for constructing, interpreting, and using an architecture view to address a specific concern (or set of concerns)". Part 4, 3.1: "Architecture viewpoints are generic, and can be stored in libraries for re-use"; it "references one or more model kinds". Stored in the *Viewpoint Library* (4.88), in the Reference Library of the Architecture Repository. In 42010: a Viewpoint **frames** Concerns and **governs** Views.
- **Example:** Which statement about architecture viewpoints is correct? (Answer: They are generic and can be stored in libraries for re-use.)
- **Don't confuse with:** *Architecture View* — viewpoint = generic template, reusable across architectures; view = specific result for one architecture. Trap: an option saying "a viewpoint is specific to one architecture" or "a view is stored in a library for re-use" is wrong. *Model Kind* (4.58: "Conventions for a type of modeling") — a viewpoint uses model kinds, the way a view uses models. *Concern* (4.37: "An interest in a system relevant to one or more of its stakeholders") — the viewpoint is built *for* concerns. **Keyword trick:** "A *specification* of the conventions…" → Viewpoint; "A *representation* of…" → View. "*references* model kinds" → Viewpoint (points to rules); "*incorporates* models" → View (contains content).
- **Word family:** viewpoint / Viewpoint Library / point of view
- **Added:** 2026-12-11 · **Mastery:** new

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

### Concern
- **Category:** togaf-term
- **Pronunciation:** /kun-SERN/ — "kun-sern" (stress on "SERN")
- **Plain meaning:** Something a stakeholder cares about in a system — a topic that matters to them. Not only a worry: it can also be a need or an interest.
- **In TOGAF:** Part 0, 4.37: "An interest in a system relevant to one or more of its stakeholders." Note: "Concerns may pertain to any aspect of the system's functioning, development, or operation, including considerations such as performance, reliability, security, distribution, and evolvability…" (see the *Pertain* entry). Same text in Part 4, 3.1. In 42010: a Stakeholder **has** Concerns; a Viewpoint **frames** them; a View **addresses** them. Concerns are identified with the stakeholders, e.g. in Stakeholder Management / stakeholder maps (Phase A) (TODO: verify section).
- **Example:** Sponsor and Finance have a *concern*: AI usage cost is not fixed, so the project needs a pricing strategy and usage guardrails. The "AI Usage Cost Control" viewpoint is built for this concern.
- **Don't confuse with:** *concern* in everyday English (= a worry; e.g. "allay concerns" in Part 0, 3.16) — the TOGAF term is wider, any *interest*. *Requirement* (a specific, testable need that the architecture must meet — a concern is broader and comes earlier). *Stakeholder* (the person or group who *has* the concern).
- **Word family:** concern / concerns / concerned (about) / concerning (= about)
- **Added:** 2026-12-11 · **Mastery:** learning

### Contextual
- **Category:** exam-english
- **Pronunciation:** /kon-TEKS-choo-ul/ — "kon-teks-choo-ul" (stress on "TEKS")
- **Plain meaning:** About the *context* — the situation, background, and reasons around something. Normal English, a bit formal or academic.
- **In TOGAF:** Name of the first and highest of the four abstraction levels (Part 0, 3.7.1 Contextual Abstraction Level). It answers **Why**: it is "focused on understanding the environment in which an enterprise operates and the context in which architecture work is planned and executed", and covers "why an enterprise undertakes architecture work, what is the scope of work, and the motivation in terms of goals, drivers, and objectives." You understand the situation *before* you design anything.
- **Example:** At the *contextual* level, the architect confirms the business goals, drivers, and scope of the architecture work.
- **Example (everyday):** The joke was funny only in context; without the *contextual* information, nobody laughed.
- **Don't confuse with:** *Conceptual* (3.7.2, the second level — **What**: requirements and services). Memory trick: con-**TEXT**-ual = the background "text" around the work (Why); con-**CEPT**-ual = the "concept" or idea of what is needed (What).
- **Word family:** context / contextual / contextually / contextualize
- **Added:** 2026-12-08 · **Mastery:** learning

### Convention (Conventions)
- **Category:** formal-english
- **Pronunciation:** /kun-VEN-shun/ — "kun-ven-shun" (stress on "VEN")
- **Plain meaning:** An agreed way of doing something, or an agreed rule about how to draw, write, or name things (for example, "boxes = locations").
- **In TOGAF:** No separate definition, but it is the key word in two definitions. Part 0, 4.21 Architecture Viewpoint: "A specification of the conventions for a particular kind of architecture view." Part 0, 4.58 Model Kind: "Conventions for a type of modeling." Example of conventions: Part 4, Table 3-1, "Outer boxes = locations; inner boxes = business functions."
- **Example:** "It establishes the conventions for constructing, interpreting, and using an architecture view…" (Part 0, 4.21 Note). Plain version: the viewpoint sets the agreed rules for how to build, read, and use the view.
- **Example (everyday):** In Canada, the *convention* is to write the street number before the street name.
- **Translation trap:** Dictionaries often give "conference / large meeting" or "custom / tradition". In a standard it is neither a meeting nor an old tradition. It means **agreed rules for a format or notation**, often written down. Usually plural ("the conventions").
- **Register:** formal / technical. In casual speech say "rules", "the usual way", or "standard format".
- **Common patterns:** "the conventions **for** sth"; "establish / follow / define conventions"; "naming conventions"; "**by** convention" (= by usual agreement); adjective *conventional* (= normal, traditional). ✗ "the conventions of constructing" (use *for*).
- **Use it in your writing:** "All diagrams in this deliverable follow the naming conventions defined in the Architecture Repository."
- **Don't confuse with:** *standard* (an official, formally approved rule — stronger); *principle* (a high-level rule of intent, e.g. Architecture Principle 4.19 — about *what* to aim for, not *how* to draw); *conventional* (adjective = ordinary, not new — a different meaning).
- **Word family:** convention / conventions / conventional / conventionally / unconventional
- **Added:** 2026-12-11 · **Mastery:** learning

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

### Frame (frame a concern)
- **Category:** formal-english
- **Pronunciation:** /FRAYM/ — "fraym" (rhymes with "name")
- **Plain meaning:** To frame a concern = to define it clearly and set the boundary around it, so it can be handled. A viewpoint "frames" a concern when the viewpoint is designed for that concern.
- **In TOGAF:** Used in the ISO/IEC/IEEE 42010 concept model on Jing's Udemy slide: "Concern is framed by Architecture Viewpoint". The Standard text does not use the verb in this sense (the diagram is Part 0 Fig. 3-10 / Part 4 Fig. 3-1, adapted from 42010); it says instead that a viewpoint is made "to address a specific concern (or set of concerns)" (Part 0, 4.21). Pair to remember: **Viewpoint frames Concern**; **View addresses Concern**. (TODO: verify the exact labels in the figure image, the text extract does not include them.)
- **Example:** In the 42010 model, a viewpoint *frames* the stakeholders' concerns, and each view governed by that viewpoint *addresses* them.
- **Example (everyday):** She *framed* the question carefully: "How can we cut costs without losing customers?"
- **Translation trap:** The usual translation is "picture frame" (noun) or "to put in a frame". In crime English "to frame someone" means to make an innocent person look guilty. In 42010 it means **to define the scope and shape of a concern** — like a camera frame, which decides what is inside the picture. It does not mean to solve the concern (that is *address*).
- **Register:** formal / academic. In casual speech say "define", "set out", or "cover".
- **Common patterns:** "frame a question / problem / issue / concern"; passive "X **is framed by** Y"; "frame sth **as** sth" (= present it in a certain way); noun *framing*. ✗ "frame on a concern".
- **Use it in your writing:** "The security viewpoint frames the concerns of the CISO and the audit team."
- **Don't confuse with:** *address* (deal with or answer a concern — what a view does); *governs* (controls / sets the rules for — what a viewpoint does to a view); *framework* (a structure of ideas or methods, e.g. the TOGAF framework — a noun, not this verb).
- **Word family:** frame / framed / framing / framework
- **Added:** 2026-12-11 · **Mastery:** learning

## G

### Generic
- **Category:** formal-english
- **Pronunciation:** /juh-NAIR-ik/ — "juh-nair-ik" (stress on "NAIR")
- **Plain meaning:** General — made for many cases, not for one particular case. The opposite is *specific*.
- **In TOGAF:** No separate definition, but it is a key exam contrast. Part 4, 3.1: "Architecture viewpoints are generic, and can be stored in libraries for re-use; an architecture view is always specific to the architecture for which it is created". Also in the Enterprise Continuum: architectures evolve "from generic to specific" (Foundation → Common Systems → Industry → Organization-Specific).
- **Example:** "Architecture viewpoints are *generic*, and can be stored in libraries for re-use" (Part 4, 3.1). Jing's case: the "AI Usage Cost Control" viewpoint is generic (any project can reuse it); the BSP project's cost control diagram is a specific view.
- **Example (everyday):** The pharmacy gave me the *generic* version of the medicine; it works the same and costs less.
- **Translation trap:** Dictionaries give "general / common". Two nuances are lost: (1) in a standard, *generic* means **reusable across many cases, not tied to one** — a positive design choice, not "ordinary"; (2) in daily speech it can be negative ("a generic answer" = boring, not personal). For medicine it means "no brand name".
- **Register:** formal / technical. In casual speech say "general", "standard", or "one-size-fits-all".
- **Common patterns:** "generic **to** specific" / "**from** generic **to** specific"; "a generic template / model / approach"; "generic vs specific". ✗ "generical" (not a word); adverb is *generically*.
- **Use it in your writing:** "We will define a generic cost-control viewpoint and store it in the Viewpoint Library, so other AI projects can reuse it."
- **Don't confuse with:** *general* (near-synonym, more everyday, also means "not detailed"); *genetic* (about genes — sounds similar); *abstract* (not concrete; generic = reusable for many cases — the Continuum lists both: "generic to specific, abstract to concrete").
- **Word family:** generic / generically / genericity (technical) / generalize
- **Added:** 2026-12-11 · **Mastery:** learning

### Govern (governs, governance)
- **Category:** formal-english
- **Pronunciation:** /GUV-ern/ — "guv-ern" (stress on "GUV"); governance = "GUV-er-nunss"
- **Plain meaning:** To control and direct something by setting the rules it must follow. "X governs Y" = X sets the rules for Y.
- **In TOGAF:** Two uses. (1) **42010 diagram sense** (Part 0 Fig. 3-10 / Part 4 Fig. 3-1, Basic Architectural Concepts, as shown on Jing's Udemy slide): "Viewpoint governs View" and "Model Kind governs Model" — the viewpoint/model kind is the rulebook; the view/model must follow it. (TODO: verify the exact figure labels; the text extract does not include them.) (2) **Governance** as a TOGAF term: Part 0, 4.14 Architecture Governance: "The practice of monitoring and directing architecture-related work. The goal is to deliver desired outcomes and adhere to relevant principles, standards, and roadmaps." Part 0, 4.49 Governance: "The discipline of monitoring and guiding the management of a business (or IS/IT landscape) to deliver the business outcomes required." Also 4.11: the ADM is used "to shape and govern business transformation".
- **Example:** In the 42010 model, each architecture view is *governed* by exactly one viewpoint, and each model is *governed* by one model kind.
- **Example (everyday):** Strict rules *govern* how banks can use customer data.
- **Translation trap:** The usual translation is "rule a country / manage". In a standard, *govern* is mostly **"set the rules that X must follow"** — no person or government is involved ("The viewpoint governs the view"). *Governance* is not the same as *management*: governance = monitoring and directing (deciding rules, checking compliance); management = doing the daily work.
- **Register:** formal / legal. In casual speech say "control", "set the rules for", or "decide".
- **Common patterns:** "X governs Y"; passive "Y **is governed by** X"; "the rules governing sth"; "Architecture Governance", "governance framework / board". ✗ "govern on / govern over sth" in this sense (use a direct object).
- **Use it in your writing:** "All AI usage in the BSP project is governed by the cost guardrails approved by the Architecture Board."
- **Don't confuse with:** *frame* (a viewpoint *frames* concerns = defines them); *address* (a view *addresses* concerns = deals with them); *manage* (run day-to-day work — governance sits above management); *government* (the people who rule a country).
- **Word family:** govern / governs / governed / governing / governance / governor / government
- **Added:** 2026-12-11 · **Mastery:** new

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

### Implicitly
- **Category:** formal-english
- **Pronunciation:** /im-PLIS-it-lee/ — "im-plis-it-lee" (stress on "PLIS")
- **Plain meaning:** In a way that is understood or present but not clearly stated or written down. The opposite is *explicitly* (clearly stated).
- **In TOGAF:** — (no special TOGAF meaning). Part 4, 3.1: "Every architecture view has an associated architecture viewpoint that describes it, at least implicitly". Part 4, 3.2: "every architecture view has an architecture viewpoint, at least implicitly, and … defining the architecture viewpoint in a systematic way … will help in assessing its effectiveness". Meaning: even if nobody wrote the viewpoint down, the view still follows some hidden choices (audience, concerns, notation).
- **Example:** "Every architecture view has an associated architecture viewpoint that describes it, *at least implicitly*" (Part 4, 3.1). Plain version: every view has a viewpoint behind it, even if no one wrote that viewpoint down.
- **Example (everyday):** He never said "no", but by not replying he *implicitly* refused.
- **Translation trap:** Dictionaries give "indirectly / hidden". Too narrow: *implicitly* means **not stated, but still really there and in effect**. "At least implicitly" means "if not written clearly, then still present without words". It is not about secrets. Second meaning: "trust sb implicitly" = trust completely, without doubt.
- **Register:** formal / academic. In casual speech say "without saying it", "unspoken", or "not written down".
- **Common patterns:** "**at least** implicitly"; "implicitly or explicitly"; "implicitly assume / accept / agree"; adjective "an implicit assumption"; verb *imply*. ✗ "implicit**ly** assumption" (use the adjective before a noun).
- **Use it in your writing:** "The current cost diagram implicitly assumes a fixed price; we will make this assumption explicit in the AI Usage Cost Control viewpoint."
- **Don't confuse with:** *explicitly* (clearly stated — the opposite); *indirectly* (through another person or step — about the route, not about being stated); *implicate* (to show someone is involved in a crime).
- **Word family:** imply / implicit / implicitly / implication / explicit / explicitly
- **Added:** 2026-12-11 · **Mastery:** new

### Incorporate
- **Category:** formal-english
- **Pronunciation:** /in-KOR-puh-rayt/ — "in-kor-puh-rayt" (stress on "KOR")
- **Plain meaning:** To include something as a real part of a bigger thing. "X incorporates Y" = Y is inside X.
- **In TOGAF:** — (no special TOGAF meaning). Key verb for the View side. Part 0, 4.58 Model Kind (Note), same text in Part 4, 3.1: "An architecture viewpoint references one or more model kinds; an architecture view incorporates one or more models." Trick: **view incorporates models = the view CONTAINS real content** (what you see). Compare Part 4, 3.1: a view "consists of one or more architecture models".
- **Example:** "…an architecture view *incorporates* one or more models" (Part 0, 4.58 Note). Plain version: the view has real models inside it, e.g. the CFO's cost diagram contains a cost model.
- **Example (everyday):** The new design *incorporates* many ideas from our customers.
- **Translation trap:** Dictionaries give "merge / combine / include". "Merge" is too strong: the models do not disappear into the view; they become **parts of** it. "Include" is close, but *incorporate* says the part is built in, not just mentioned. Second meaning: "to incorporate a company" = make it a legal company ("Inc.").
- **Register:** formal / written. In casual speech say "include", "contain", or "build in".
- **Common patterns:** "X incorporates Y"; "incorporate Y **into / in** X"; passive "Y is incorporated into X". ✗ "incorporate with Y" (use *into*).
- **Use it in your writing:** "The cost control view incorporates the monthly usage model and the provider pricing model."
- **Don't confuse with:** *reference* (its pair: a viewpoint **references** model kinds = points to them, does not contain them; a view **incorporates** models = contains them). *consist of* (near-synonym; "consists of" lists all the parts). *cooperate* (work together — sounds a bit similar).
- **Word family:** incorporate / incorporated / incorporation / Inc.
- **Added:** 2026-12-11 · **Mastery:** new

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

### Model Kind
- **Category:** togaf-term
- **Pronunciation:** /MOD-ul KYND/ — "mod-ul kynd"
- **Plain meaning:** The rules for one type of model — what symbols, notation, and content that kind of model uses (for example, "a location map" or "a BPMN process diagram").
- **In TOGAF:** Part 0, 4.58: "Conventions for a type of modeling." Note: "An architecture viewpoint references one or more model kinds; an architecture view incorporates one or more models." Part 4, 3.1: "A 'Model Kind' establishes conventions for a type of modeling." In 42010: Model Kind **governs** Model, the same way Viewpoint governs View. Pattern: rule level = Viewpoint + Model Kind; content level = View + Model.
- **Example:** An architecture viewpoint references one or more ______; an architecture view incorporates one or more models. (Answer: model kinds.)
- **Don't confuse with:** *Architecture Model* (4.17: "A representation of a subject of interest" — the real, filled-in model; model kind = the rules for it). *Architecture Viewpoint* (rules for a whole view, which may use several model kinds). *Metamodel* (defines entity types and relationships for all models in the enterprise, not the conventions of one modeling type).
- **Word family:** model / modeling / model kind / metamodel
- **Added:** 2026-12-11 · **Mastery:** new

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

### Reference (verb)
- **Category:** formal-english
- **Pronunciation:** /REF-er-unss/ — "ref-er-unss" (stress on "REF")
- **Plain meaning:** As a verb: to point to or name something that exists somewhere else, without copying it inside. "X references Y" = X says "use Y", but Y stays outside X.
- **In TOGAF:** — (no special TOGAF meaning). Key verb for the Viewpoint side. Part 0, 4.58 Model Kind (Note), same text in Part 4, 3.1: "An architecture viewpoint references one or more model kinds; an architecture view incorporates one or more models." Trick: **viewpoint references model kinds = the viewpoint POINTS TO rules** (where you look from); it holds no real content.
- **Example:** "An architecture viewpoint *references* one or more model kinds" (Part 0, 4.58 Note). Plain version: the viewpoint says which types of model to use (for example "use a location map"), but it contains no actual model.
- **Example (everyday):** The report *references* three earlier studies in its footnotes.
- **Translation trap:** The usual translation is the noun "reference" (a book you look things up in, or a letter about a job candidate) or "refer to / cite". As a technical verb it means **point to without containing** — like a link or a footnote. It does not mean "use as a model to copy" or "consult for help".
- **Register:** formal / technical (the verb use is common in IT and documents). In casual speech say "point to", "mention", or "refer to".
- **Common patterns:** "X references Y" (direct object, no preposition); "as referenced in Section 3"; noun "a reference **to** sth". ✗ "references to Y" as a verb ("the viewpoint references to model kinds" is wrong — use *refers to* or *references*).
- **Use it in your writing:** "The AI Usage Cost Control viewpoint references two model kinds: a cost breakdown table and a usage trend chart."
- **Don't confuse with:** *incorporate* (its pair: a view **incorporates** models = contains them; a viewpoint **references** model kinds = points to them). *refer to* (same idea, less technical, needs *to*). *reverence* (deep respect — sounds similar).
- **Word family:** refer / reference / referenced / referencing / referral
- **Added:** 2026-12-11 · **Mastery:** new

### Representation
- **Category:** formal-english
- **Pronunciation:** /rep-ri-zen-TAY-shun/ — "rep-ri-zen-tay-shun" (stress on "TAY")
- **Plain meaning:** A picture, model, or description that shows something real. It is the *result you can look at*, not the rules for making it.
- **In TOGAF:** No separate definition, but the key word in two definitions. Part 0, 4.20 Architecture View: "A representation of a system from the perspective of a related set of concerns." Part 0, 4.17 Architecture Model: "A representation of a subject of interest." Trick: **representation → View (or Model) = what you see**, the real content. If an exam option begins "A representation of…", think View/Model, not Viewpoint.
- **Example:** "A *representation* of a system from the perspective of a related set of concerns" (Part 0, 4.20). Jing's case: the diagram made for the CFO is a representation, so it is a **view**, not a viewpoint.
- **Example (everyday):** The map is a simple *representation* of the subway lines, not their real shape.
- **Translation trap:** Dictionaries often give "representative / acting for someone" (a person who speaks for a group, or "representation" in parliament). In definitions it means **a thing that shows or stands for something else** — a picture or model. It is countable here ("a representation").
- **Register:** formal / academic. In casual speech say "picture", "model", or "description".
- **Common patterns:** "a representation **of** sth"; "a simplified / visual / graphical representation"; verb "X represents Y". ✗ "a representation for a system" (use *of*).
- **Use it in your writing:** "Figure 2 is a simplified representation of the current application landscape for the Finance stakeholders."
- **Don't confuse with:** *specification* (its pair: **specification → Viewpoint** = the rules; **representation → View** = the result). *representative* (a person who acts for others). *presentation* (a talk with slides — no "re-").
- **Word family:** represent / representation / representative / representational
- **Added:** 2026-12-11 · **Mastery:** new

## S

### Schema (Schemas)
- **Category:** formal-english
- **Pronunciation:** /SKEE-muh/ — "skee-muh" (stress on "SKEE"; "sch" sounds like "sk")
- **Plain meaning:** A defined structure or template that says what parts something has and how they fit — the empty form, not the filled-in content.
- **In TOGAF:** Part 0, 4.21 Note: "An architecture viewpoint can also be seen as the definition or schema for that kind of architecture view." Part 4, 3.1 contrasts "the content and schema of a view" (view = content, viewpoint = schema). Part 4, 3.3.1: "standard architecture viewpoints (i.e., templates or schemas)". Also used for data: "database schemas" (Part 1, Phase C).
- **Example:** "Making this distinction between the content and schema of a view may seem at first to be an unnecessary overhead, but it provides a mechanism for re-using architecture viewpoints across different architectures." (Part 4, 3.1)
- **Example (everyday):** Before we load the data, check that the file matches the database *schema*.
- **Translation trap:** Dictionaries may give "outline / plan / diagram". Those are too loose. A schema is a **formal structure that other things must fit**, like a template. It is not a rough plan, and not the drawing itself.
- **Register:** technical / academic. In casual speech say "template", "structure", or "format".
- **Common patterns:** "the schema **for** sth"; "database / XML schema"; "content vs schema"; plural "schemas" (Standard's form) or "schemata" (rare, academic). ✗ "a schema of data" is unusual — say "a data schema" or "the schema for the data".
- **Use it in your writing:** "Each architecture view in this document follows the schema defined in the corresponding viewpoint."
- **Don't confuse with:** *scheme* (a plan or system, sometimes a dishonest plan — "a pension scheme", "a scam scheme"); *schematic* (a simple technical drawing, e.g. an electrical diagram); *model* (a representation of real things — a schema is the structure a model follows).
- **Word family:** schema / schemas / schemata / schematic
- **Added:** 2026-12-11 · **Mastery:** new

### Specification
- **Category:** formal-english
- **Pronunciation:** /spes-i-fi-KAY-shun/ — "spes-i-fi-kay-shun" (stress on "KAY")
- **Plain meaning:** A detailed, exact description of what something must be or how it must be made — the rules, not the finished thing.
- **In TOGAF:** No separate definition, but the key word in Part 0, 4.21 Architecture Viewpoint: "A specification of the conventions for a particular kind of architecture view." Also Part 4, 3.1: a viewpoint library is "a collection of the specifications of architecture viewpoints". Trick: **specification → Viewpoint = the rules / where you look from**. If an exam option begins "A specification of the conventions…", the answer is Viewpoint, not View.
- **Example:** "A *specification* of the conventions for a particular kind of architecture view" (Part 0, 4.21). Plain version: a viewpoint writes down the rules for one kind of view.
- **Example (everyday):** The builder followed the architect's *specifications* for the kitchen: size, materials, and colours.
- **Translation trap:** The short translation "specs" makes learners think of product numbers (CPU speed, screen size). In a standard it means **a written set of exact rules or requirements** that something must follow. It describes what to make, it is not the thing made. Countable: "a specification", "specifications".
- **Register:** formal / technical. In casual speech say "the rules", "the requirements", or "specs".
- **Common patterns:** "a specification **of / for** sth"; "meet / follow the specification(s)"; "**to** specification" (= exactly as required); verb "specify sth". ✗ "a specification about sth" (use *of* or *for*).
- **Use it in your writing:** "The appendix contains the specification of the cost control viewpoint: stakeholders, concerns, and model kinds."
- **Don't confuse with:** *representation* (its pair: **representation → View** = what you see; **specification → Viewpoint** = the rules). *description* (wider and less strict — any account of something). *specific* (adjective = particular; a view is specific, a viewpoint is generic — do not mix "specific" with "specification").
- **Word family:** specify / specification / specific / specifically / spec
- **Added:** 2026-12-11 · **Mastery:** new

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

### Vantage Point
- **Category:** formal-english
- **Pronunciation:** /VAN-tij poynt/ — "van-tij poynt" (stress on "VAN")
- **Plain meaning:** The place or position you look from. A different vantage point lets you see different things.
- **In TOGAF:** No special definition. Used to explain viewpoint. Part 4, 3.1: "An architecture view is what you see; an architecture viewpoint is where you are looking from — the vantage point or perspective that determines what you see". Jing's Udemy slide repeats this.
- **Example:** The architecture viewpoint is the *vantage point* that determines what the stakeholder can see of the system; the view is what they actually see.
- **Example (everyday):** From the top of the CN Tower, you have a great *vantage point* over Toronto.
- **Translation trap:** Learners often link "vantage" to "advantage" and translate it as "advantage point / strong position". In this sentence it simply means **the position you look from** (a point of view). It can also mean "a good place to watch from", but there is no idea of winning or benefit here.
- **Register:** formal / written. In casual speech say "point of view", "angle", or "where you stand".
- **Common patterns:** "**from** the vantage point **of** sb/sth"; "a good / useful vantage point"; "from this vantage point, …". ✗ "in the vantage point" (use *from*).
- **Use it in your writing:** "From the vantage point of the operations team, the main concern is system availability."
- **Don't confuse with:** *advantage* (a benefit — not the same word); *perspective* (near-synonym, used in the definition of Architecture View 4.20, "from the perspective of a related set of concerns" — more abstract); *viewpoint* (in TOGAF a defined term = a specification of conventions; *vantage point* is only the plain-English image used to explain it).
- **Word family:** vantage / vantage point / advantage (related origin, different meaning)
- **Added:** 2026-12-11 · **Mastery:** new

## W

## X

## Y

## Z

## 0-9
