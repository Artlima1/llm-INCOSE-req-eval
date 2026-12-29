# RQ2 — R3 (Appropriate Subject-Verb)

Source: existing zero-shot Claude Haiku results, original and rewritten requirement reports.
R3 was selected for detailed analysis because it obtained the
second-lowest pooled F1-score (20.83%) among rules with at least
10 annotated violations.
The analysis covers 34 misclassifications (26 false negatives
and 8 false positives) from the original and rewritten
requirements. Four additional errors from File 1 were excluded
because their LLM explanations were unavailable.

Positive class = violation. Each error receives one primary category based on the model’s stated explanation; categories can overlap conceptually. This is a descriptive, single-reviewer analysis against dataset labels, not independent relabeling.

INCOSE Guide to Writing Requirements, v4 (1 July 2023), §4.1.3, pp. 66–69: subject and verb must suit the entity addressed, with attention to the level of the requirement set and the difference between entities and their characteristics. The guide permits appropriate lower-level constraints and personnel roles at relevant levels. Passive voice itself is governed by R2; the R3 concern here is the identity/appropriateness of the subject.

| Error | Category | Interpretation                                                       | Originals | Rewrites | Total |
| ----- | -------- | -------------------------------------------------------------------- | --------: | -------: | ----: |
| FN    | A        | Actor or requirement-level appropriateness overlooked                |         4 |        2 |     6 |
| FN    | B        | Characteristic/event/feature accepted as subject                     |         5 |        2 |     7 |
| FN    | C        | Passive construction or implicit responsible actor accepted          |         4 |        4 |     8 |
| FN    | D        | Missing or pronoun subject inferred                                  |         2 |        0 |     2 |
| FN    | E        | Apparently suitable subject/verb; label disagreement unresolved      |         2 |        1 |     3 |
| FP    | F        | Potentially relevant subject/actor objection despite compliant label |         2 |        0 |     2 |
| FP    | G        | Vagueness or verifiability conflated with R3                         |         2 |        0 |     2 |
| FP    | H        | Overly restrictive interpretation of verb/object or characteristic   |         2 |        0 |     2 |
| FP    | I        | Malformed or incomplete statement flagged                            |         2 |        0 |     2 |

## Case-by-case coding

### Originals — 54125dc3-2e28-4f9f-bee6-97118e6271c2 (FN, A)

**Requirement:** The Maintenance Technician wiil provide a daily supply of lids to every installation robot.

**LLM explanation:** Rule R3 requires the subject and verb to be appropriate to the entity the statement refers to. The subject is "The Maintenance Technician", a human actor, and the verb "provide" (a supply action) is something a person can do. Supplying lids to robots is a plausible action for a technician, so the subject-verb pairing fits the entity. The typo "wiil" is a spelling/modal-verb error (should be "will") and does not change the subject-verb appropriateness, so it is not a violation of R3 (it may be relevant to other rules).

**Coding rationale:** Accepts a human maintenance role because a technician can supply lids; does not establish whether the actor is appropriate to the requirement set.

### Originals — c7efefce-883a-4740-a43e-d302fa89d58e (FN, D)

**Requirement:** It must power up quickly once commanded.

**LLM explanation:** The requirement's subject is "It" (the system/product under specification), and the verb "power up" is an action a system or device can perform. The subject and verb are appropriate to the entity being described. The vague term "quickly" is a separate issue (measurability), not a violation of the subject-verb appropriateness rule R3.

**Coding rationale:** Infers that the pronoun It refers to the system so accepts the subject.

### Originals — a3a1bf3b-0303-4182-be29-22bec454ab59 (FN, C)

**Requirement:** Normally, a self-test should be performed at power-up.

**LLM explanation:** Rule R3 requires the subject and verb to be appropriate to the entity the statement refers to. Here the subject is "a self-test" and the verb phrase is "should be performed." A self-test is an activity that can be performed, so the subject-verb pairing is semantically appropriate. The requirement does have other issues (vague "Normally," and "should" rather than "shall"), but those fall under other rules, not R3. The subject-verb pairing itself is appropriate, so the requirement complies with R3.

**Coding rationale:** Accepts a self-test as something that can be performed rather than identifying the responsible system.

### Originals — 1f287860-3f01-487f-a2c7-10096664a147 (FN, B)

**Requirement:** The jar's position should not move on the conveyer belt during lid installation, if possible.

**LLM explanation:** The subject is "the jar's position," which is a property of the jar, and the verb "should not move" is a state/behavior that a position can reasonably be described as doing or not doing (i.e., the jar does not move). The subject-verb pairing is logically coherent. The weakness of the requirement is the vague "if possible" qualifier, which relates to R-rules on ambiguity/verifiability rather than to subject-verb appropriateness. Under R3 the subject and verb fit the entity, so it complies.

**Coding rationale:** Accepts the jar position, a characteristic, as the subject instead of checking whether the entity owning that characteristic should be specified.

### Originals — e5069573-c237-468f-b452-f70083d39393 (FN, C)

**Requirement:** Lids shall be installed on the Jars with a torque consistent with the jar size and material such that the jar is not broken,

**LLM explanation:** The subject "Lids" is a physical component and the verb "installed" (with a torque applied) is an action that lids can appropriately undergo. "Jars" is the correct object for lids to be installed on. The outcomes listed (jar not broken, good seal established, human removes lid) are attributes that physical entities and people can meaningfully have or perform. The subject-verb pairing is appropriate to the entities referenced, so the rule is satisfied.

**Coding rationale:** Accepts lids undergoing installation without identifying the responsible installer.

### Originals — df6298aa-b108-4ac0-bf73-3d6b883dadf5 (FN, E)

**Requirement:** The LIR must report changes in state or status immediately.

**LLM explanation:** The subject is "The LIR" (presumably a system or component, e.g., a Line Interface Read unit or similar), and the verb "must report" is an action that a system/component can appropriately perform. The subject-verb pairing is appropriate to the entity: a device or system reporting state changes is a natural, correct match. The vagueness of "immediately" is a separate rule concern (not R3), so it does not affect the subject-verb appropriateness here.

**Coding rationale:** LIR and reporting are apparently appropriate; no clear R3-specific reason for the dataset violation is established by the available text.

### Originals — 9ff2d065-4aac-4fad-bec1-fef28b461e5a (FN, B)

**Requirement:** Shutdown shall occur automatically.

**LLM explanation:** The subject is "Shutdown", which is an event or process, and the verb "occur" is an intransitive verb describing something that happens. Events and processes naturally "occur," so the subject-verb pairing is appropriate to the entity. The requirement does not attempt to have a system-level entity perform an action it cannot perform, so it does not violate R3. (Note: the requirement is weak in not identifying the responsible system, but that is a different rule.)

**Coding rationale:** Accepts shutdown as an event that can occur, despite not naming the entity responsible for shutting down.

### Originals — 1910de0a-054a-407d-b782-ae3ade769935 (FP, F)

**Requirement:** Facility power shall be used to operate the LIR using standard power connectors.

**LLM explanation:** The subject is "Facility power", which is an energy source and cannot perform the action "be used to operate". The requirement is really about the facility supplying power to the LIR, so the subject-verb pairing is semantically inappropriate to the entity. Power is not an actor that is "used" to "operate" a device in the way the sentence implies; the verb phrase is awkward for the subject. The subject should be the facility or the LIR's power interface, with a verb such as "supply" or "provide". Because the subject-verb combination does not fit the entity referred to, the requirement violates R3.

**Coding rationale:** Flags power as an inappropriate actor in a passive statement; a plausible concern under R3, although the label is compliant.

### Originals — cd3e21de-1949-4536-a155-17c89b6ec6e9 (FN, E)

**Requirement:** The LIR must be capable of quickly fitting through a 3 x 7 door when fully assembled.

**LLM explanation:** The subject is "The LIR" (a physical system/unit under specification), and the verb phrase "must be capable of ... fitting through a door" is appropriate for a physical object: a physical entity can fit through an opening. The subject-verb pairing is therefore appropriate to the entity. The vagueness of "quickly" and the unit "3 x 7" are issues for other rules (ambiguity/measurable terms), not the subject-verb appropriateness rule R3.

**Coding rationale:** LIR and fitting through a door are apparently compatible; the available evidence does not establish why R3 is labeled violated.

### Originals — 39f61d05-0b60-4770-b765-7c6dff722a72 (FN, A)

**Requirement:** Anyone within the production facility should be able to move the robot.

**LLM explanation:** The rule asks that the subject and verb fit the entity the statement refers to. The subject here is "Anyone within the production facility," a person or a set of people, and the verb phrase "should be able to move the robot" describes a human capability. People can move a robot, so the subject and verb pair is appropriate. The "should" wording is a separate concern under other INCOSE rules (e.g., use of "shall" for requirements), not a subject-verb mismatch. No glossary section is present to consider.

**Coding rationale:** Accepts people as appropriate because they can move a robot; overlooks whether the statement should specify the system enabling the move.

### Originals — a5399c8c-6f12-47ae-905c-f48711427dbb (FP, G)

**Requirement:** The LIR shall try to limit noise so as not to hurt people’s ears, as much as possible.

**LLM explanation:** The subject is "The LIR" (presumably a system/device, a Lunar/Lander-type or similar system element), and the verb "shall try to limit" is a vague, non-verifiable action. "Try" implies effort rather than a definitive obligation, which is not appropriate for a binding requirement on a system entity. Additionally, a system can limit noise, so the subject-verb pairing itself is arguably plausible, but the verb phrase "try to ... as much as possible" makes the requirement's expected behavior indeterminate. The rule R3 concerns whether the subject and verb fit the entity; here "try" is not an appropriate verb for a "shall" requirement because it does not define a verifiable capability. This is a violation of the appropriateness of the verb to the entity's required behavior.

**Coding rationale:** Flags try to limit and as much as possible as vague/non-verifiable despite acknowledging that a system can limit noise.

### Originals — 24ae9455-3891-436d-8ffa-98fc1806cba9 (FN, B)

**Requirement:** Failures shouldn't occur no less than about 90 days.

**LLM explanation:** The requirement's subject is "Failures" and its verb is "shouldn't occur," which is an appropriate subject-verb pairing, since failures are events that can occur or not. The rule R3 concerns whether the subject and verb fit the entity being described, and here they do. The problems with this requirement (vague "about," "no less than about," non-binding "should," and the unclear meaning of the time bound) are issues with other INCOSE rules (e.g., vagueness, imprecision, and use of "should"), not with the subject-verb pairing itself.

**Coding rationale:** Accepts failures as events that can occur, rather than considering the system subject whose reliability is constrained.

### Originals — 93652f3e-a880-407d-b83a-1b4cef84fb64 (FN, C)

**Requirement:** The LIR shall be packaged such that the packaging is within acceptable shipping crate size and weight limits.

**LLM explanation:** The subject is "The LIR" (a hardware unit) and the verb "shall be packaged" is an appropriate action for a physical item. The predicate "the packaging is within acceptable shipping crate size and weight limits" is a state that a package can meet, so the subject-verb pairing fits the entity. No mismatch between subject and verb is evident.

**Coding rationale:** Accepts the LIR as an object that can be packaged without questioning whether another entity performs the action; exact intended level is unavailable.

### Originals — c22ef4a5-621b-4d1c-a6fc-ff08a23ed2a2 (FN, A)

**Requirement:** All LIR parts must be interchangeable.

**LLM explanation:** Rule R3 asks that the subject and verb fit the entity the statement refers to. Here the subject is "All LIR parts" (physical components) and the verb is "must be," which is a property/state verb. Parts can meaningfully possess the characteristic of being interchangeable, so the subject-verb pairing is appropriate. No mismatch such as a system performing a non-system action or a document "being" a function is present.

**Coding rationale:** Accepts the physical parts as entities with an appropriate property; does not establish whether the specified level is appropriate.

### Originals — 5ca5b32c-3aef-4c4f-a7d0-4d9e7ba57c27 (FN, C)

**Requirement:** All applicable EPA, OSHA, and FDA requirements shall be complied with, when reasonably achievable.

**LLM explanation:** The requirement's subject is "All applicable EPA, OSHA, and FDA requirements," which is a set of regulations. The verb "shall be complied with" is a passive construction that expresses an obligation on the system/project to comply. Regulations are not able to comply themselves, but the statement is written in a way where the implied actor (the system or organization) is the one that must comply; the passive voice avoids naming the wrong entity. The subject-verb pairing is therefore not inappropriate to the entity referred to; the requirements are the objects of compliance, which is a common and accepted INCOSE-style phrasing. The vague "when reasonably achievable" qualifier is a different rule (ambiguity/vagueness), not a subject-verb issue. No subject-verb mismatch is evident, so the requirement complies with R3.

**Coding rationale:** Infers a responsible actor in a passive compliance statement rather than requiring it to be stated.

### Originals — 8919afd1-db7d-4c8b-b3ba-3e2c8266323f (FP, H)

**Requirement:** The system shall operate within operational charts.

**LLM explanation:** The subject "the system" is a valid system entity, and "shall operate" is a verb that a system can perform. However, the requirement says the system operates "within operational charts," which is an odd object: charts are documents/visual representations, not an operating environment or domain in which a system operates. The verb-object pairing is semantically inappropriate for the entity (a system cannot meaningfully operate within a chart). This is a mismatch between the subject/verb and what the statement refers to, so it violates R3 in the sense of an inappropriate subject-verb relationship. Note the judgment is somewhat borderline since the intended meaning (e.g., within operational limits/envelopes shown on charts) may be inferred, but as written the verb-subject-object combination is not appropriate.

**Coding rationale:** Acknowledges system/operate is valid, but flags the odd verb-object relation with operational charts.

### Originals — bee79059-bbfc-486c-b801-6807b5264cc1 (FP, G)

**Requirement:** The system shall be intuitive and easy-to-use.

**LLM explanation:** The subject is "The system," which is a valid entity for a requirement. However, the verb phrase "shall be intuitive and easy-to-use" attributes subjective human-experience qualities (intuitiveness, ease of use) to a system. These are not verifiable actions the system performs; they describe a user's perception, so the predicate is not appropriate to the entity. This mismatch between the subject and what the statement asserts violates R3, which requires the subject and verb to be appropriate to the entity referred to.

**Coding rationale:** Treats subjective/non-verifiable usability terms as inappropriate to a system.

### Originals — f2665b26-dcca-4dd2-b639-6483dcf3d894 (FP, I)

**Requirement:** ".....If the accuracy of temperature difference is not yet or or not more guaranteed

**LLM explanation:** The requirement is a fragment ("If the accuracy of temperature difference is not yet or or not more guaranteed") with a stray leading ellipsis, a duplicated "or", and no clear main clause or actor. Its subject is "the accuracy of temperature difference," which is a property, and the predicate "is not yet or not more guaranteed" is a state rather than an action the subject can perform. Guaranteeing is typically done by a system or supplier, so the subject-verb pairing is inappropriate for the entity being described. The sentence is garbled, so it cannot be read as an appropriate subject-verb statement. This violates R3.

**Coding rationale:** Flags a malformed fragment lacking main clause or actor; plausible R3 overlap even though the label is compliant.

### Originals — f9481c2f-7518-4a29-96e6-f7420f3fa559 (FN, D)

**Requirement:** User Need: Must have non-inferior performance compared to closest competitive options

**LLM explanation:** The text is labeled a "User Need" rather than a system requirement, and its subject is implicit (the product/system under consideration) with the verb "must have." Performance is a property the system can possess, so "must have non-inferior performance" is an appropriate subject-verb pairing for the entity it refers to. The statement does not assign an inappropriate action to the entity (e.g., a system "thinking" or a document "executing"). The phrasing is somewhat awkward and lacks a clearly named subject, but the subject-verb combination itself fits the entity. Under R3 alone, it complies.

**Coding rationale:** Infers an unstated product/system as the subject of the user need.

### Originals — f7a30de6-d74b-4e1f-9765-2f4477524b0d (FN, A)

**Requirement:** The weather shall not affect component's function.

**LLM explanation:** The subject is "The weather", which is an environmental phenomenon, and the verb "affect" is used with "component's function". The rule asks that the subject and verb be appropriate to the entity the statement refers to. Weather can plausibly affect a component's function, so the subject-verb pairing is semantically sensible. The requirement is an environmental-robustness statement and the subject and verb fit together. No glossary section is present. This complies with R3.

**Coding rationale:** Accepts weather as an environmental subject because it can affect a component; overlooks whether the requirement should be on the component.

### Originals — 7de38575-1ad5-4ee1-ba69-324abebfb356 (FP, I)

**Requirement:** Requirements that encompass everything... ie xxx needs to fulfil requirements inclusive but not limited to abc

**LLM explanation:** The text is not a well-formed requirement statement. It has no clear entity with an appropriate subject-verb pairing: "Requirements that encompass everything" is a fragment whose subject ("Requirements") cannot itself "encompass everything" in a verifiable sense, and "xxx needs to fulfil requirements" uses a placeholder entity with a vague verb phrase. The statement does not identify a system or actor whose behaviour is specified, so it fails to ensure the subject and verb are appropriate to the entity the statement refers to.

**Coding rationale:** Flags the fragment and placeholder entity as lacking an appropriate subject and verb.

### Originals — d44a13df-19f9-44d4-a755-e9990ef317da (FN, B)

**Requirement:** This "detector's" probability of detection will be 100%.

**LLM explanation:** The subject is "detector's probability of detection," a performance measure that can be stated as a value. The verb "will be" is a stative/descriptive verb that fits a quantity-valued attribute. The subject and verb are appropriate to the entity referred to (a detector's performance). The requirement is technically unrealistic (100% detection probability), but that is a feasibility/verifiability concern, not a subject-verb mismatch under R3.

**Coding rationale:** Accepts probability of detection as a quantity-valued subject instead of the detector as subject.

### Originals — 71964fa7-ddce-4a32-9dfd-de713cef65e4 (FN, B)

**Requirement:** When the system is charging, addtl. user features are not available.

**LLM explanation:** Rule R3 requires the subject and verb to be appropriate to the entity referred to. The subject here is "additional user features" and the verb is "are not available." Features can meaningfully be available or unavailable, so the subject-verb pairing is appropriate. The main issue with the requirement is the abbreviation "addtl.", which is a clarity/terminology problem rather than a subject-verb mismatch, so it does not violate R3.

**Coding rationale:** Accepts feature availability as a state of features, rather than checking whether the requirement should specify the system behavior.

### Originals — 27fc318e-bef6-4fcc-8baf-bb8e3c824be2 (FP, F)

**Requirement:** The system shall have an alarm feature so that the user can wake up on time (and the user must be able to change the volume of the alarm, etc.).

**LLM explanation:** The requirement's subject is "The system," and its main verb "shall have" is an appropriate verb for a system that provides an alarm feature. However, the parenthetical clause "the user must be able to change the volume of the alarm" places an obligation on the user, who is not the system under specification. A user cannot be bound by a "must" requirement in a system requirement statement, so the subject of that clause is inappropriate to the entity the statement is about. Additionally, "have an alarm feature so that the user can wake up on time" describes a purpose rather than a verifiable system behavior, and the "etc." is vague. Under R3, the subject-verb pairing in the embedded clause is inappropriate for the referenced entity.

**Coding rationale:** Flags a user obligation in the embedded clause of a system requirement; potentially reasonable under the guide, despite the compliant label.

### Originals — 73140c6c-faa9-448d-bf97-15b583feda2f (FP, H)

**Requirement:** The system shall cost less than $1 USD, if possible.

**LLM explanation:** Rule R3 requires the subject and verb to be appropriate to the entity the statement refers to. The subject "The system" is a product entity, and "shall cost less than $1 USD" uses a verb phrase that describes a property of the system. However, "cost" is a verb describing an economic attribute that a system does not actively perform; the system's cost is determined by its procurement or production, not by the system itself acting. Strictly, the verb "cost" is an odd fit for a system as an actor, and the phrase "if possible" makes the obligation conditional and vague. The subject-verb pairing is not clearly inappropriate in the sense of a human or non-product actor, but the verb choice ("cost") describes an external economic outcome rather than a capability or characteristic the system itself exhibits. Given the focus on subject-verb appropriateness, this is a mild mismatch: the system cannot itself "cost" anything, so the statement's verb is not appropriate to its subject.

**Coding rationale:** Treats cost as an action the system cannot perform, rather than a valid characteristic of an entity.

### Rewrites — 32c9cbf3-de10-49cb-a968-fa7d699b57c5 (FN, B)

**Requirement:** The System_Health_and_Status message format shall follow the structure specified within the FCR Software Interface Control Document.

**LLM explanation:** The subject is "The System_Health_and_Status message format," which is a product/artifact that can appropriately be required to "follow" a structure. The verb "shall follow" is appropriate for a message format conforming to a specified structure defined in an interface document. The subject-verb pairing is suitable for the entity described, so R3 is satisfied.

**Coding rationale:** Accepts a message format (a characteristic/artifact) as a subject that can follow a structure; intended specification level is not established.

### Rewrites — 39f61d05-0b60-4770-b765-7c6dff722a72 (FN, A)

**Requirement:** Anyone within the production facility shall be able to move the robot.

**LLM explanation:** The rule asks that the subject and verb be appropriate to the entity the statement refers to. The subject here is "Anyone within the production facility," a person, and the verb phrase "shall be able to move the robot" describes a capability that a person can have. Human subjects with a capability verb ("be able to") are appropriate, so the subject-verb pairing fits the entity. Some might argue "move the robot" is vague, but that concerns a different rule, not subject-verb appropriateness.

**Coding rationale:** Accepts human capability to move a robot instead of considering the system behavior that enables it.

### Rewrites — 704b0f74-1b2a-4535-ad70-babe943844eb (FN, C)

**Requirement:** Time shall be reported with an accuracy of at least 1/10 second.

**LLM explanation:** The subject "Time" is an abstract quantity, and the verb "reported" is not an action that a time value performs on its own; however, the requirement is about a system reporting time values, so the subject-verb pairing is conventional in requirements phrasing and the intended entity (the system reporting time) is implicit. The statement is a standard, understandable form and the verb "reported" fits a timekeeping system's output. Strictly under R3, the subject and verb are appropriate to the entity being described (time as reported by the system), so it does not violate the rule. Note the entity actually performing the reporting is not named, which is a concern under other rules (e.g., completeness/clarity), not the appropriate subject-verb rule.

**Coding rationale:** Accepts an implicit reporting system in a passive statement about time.

### Rewrites — 71964fa7-ddce-4a32-9dfd-de713cef65e4 (FN, B)

**Requirement:** When the system is charging, the features specified in Functional Requirements 19 through 26 are not available.

**LLM explanation:** The subject is "the features specified in Functional Requirements 19 through 26," which are functional capabilities of the system. The verb "are not available" describes whether features can be accessed or used, which is an appropriate predicate for features. The subject-verb pairing fits the entity being described, so the requirement does not violate R3.

**Coding rationale:** Accepts features as subjects that can be available, rather than checking whether the system should be the subject.

### Rewrites — 93652f3e-a880-407d-b83a-1b4cef84fb64 (FN, C)

**Requirement:** The LIR shall be packaged such that the packaging is within a maximum shipping crate size of 30x40x35 cm and a maximum weight of 5 kg.

**LLM explanation:** The subject is "The LIR" (a hardware unit), and the verb "shall be packaged" is appropriate for a physical item that can be packaged. The statement constrains the packaging to a crate size and weight, which is a sensible property for a physical entity. The subject and verb are consistent with each other and with the entity, so R3 is satisfied. The phrasing "packaging is within a maximum" is somewhat awkward but does not violate the subject-verb appropriateness rule.

**Coding rationale:** Accepts the LIR as an item that can be packaged; actor or requirement-set context is not established.

### Rewrites — 93bb20dd-e53d-468c-b352-7808f479b781 (FN, A)

**Requirement:** The design shall utilize commercial off-the-shelf (COTS) products for at least 50% of components.

**LLM explanation:** The subject is "The design," which is an appropriate entity for a requirement about component sourcing. The verb "shall utilize" is an appropriate action for a design to perform in the sense of incorporating components (it uses COTS products). A design can reasonably be said to utilize components, so the subject-verb pairing is appropriate. The requirement does not assign an inappropriate action to the entity (e.g., a design that "shall detect" or a system that "shall be reliable"). Rule R3 is satisfied.

**Coding rationale:** Treats a design as an entity that can use components, rather than checking the appropriate entity/level.

### Rewrites — e5069573-c237-468f-b452-f70083d39393 (FN, C)

**Requirement:** Lids shall be installed on the jars with a torque of 1.5 ± 0.2 Nm, appropriate for standard glass Austrian jam jars, to ensure the following: (a) the jar is not damaged, (b) a seal is established such that the leak rate does not exceed 1 x 10^-3 mbar·L/s when tested at room temperature, and (c) the lid can be removed by hand with a torque not exceeding 2.5 Nm, without the use of special tools or aids.

**LLM explanation:** The subject is "Lids" and the verb "shall be installed" is a physical action that lids can appropriately undergo (they are installed on jars). The subject-verb pairing is appropriate to the entity. The other actions (ensuring the jar is not damaged, establishing a seal, being removed by hand) are also actions that a lid and jar system can appropriately perform or be subject to. The rule concerns the subject-verb match, not other quality issues such as vague terms or multiple requirements in one statement, so no violation of R3 is found.

**Coding rationale:** Accepts lids as objects undergoing installation without identifying the installer.

### Rewrites — f2665b26-dcca-4dd2-b639-6483dcf3d894 (FN, C)

**Requirement:** If the accuracy of the temperature difference is not guaranteed, the process shall be halted.

**LLM explanation:** The requirement's subject is "the process" and its verb is "shall be halted." A process is an appropriate entity to be halted, and the passive construction is consistent with a system-level behavior. The conditional clause "If the accuracy of the temperature difference is not guaranteed" has a subject ("accuracy") that is a property, and the verb "is not guaranteed" is a state, which is acceptable in a conditional trigger. The main subject-verb pairing (process / shall be halted) is appropriate to the entity referred to, so the rule is satisfied.

**Coding rationale:** Accepts a process as something halted and the passive construction as system-level behavior.

### Rewrites — f9481c2f-7518-4a29-96e6-f7420f3fa559 (FN, E)

**Requirement:** User Need: The system must achieve performance on all metrics specified in Balanced Scorecard 09-16 that is no worse than the current values for the Lid Uninstaller Robot (LUR) and Lid Setup Robot (LSR), as documented in the Competitor Registry.

**LLM explanation:** The requirement's subject is "the system," which is the entity being specified, and the verb "must achieve" expresses a performance obligation that a system can appropriately satisfy. The statement is framed as a user need, but the subject-verb pairing itself is appropriate: a system achieving performance metrics is a sensible, testable-in-principle claim. The comparison targets (LUR and LSR) are referenced as objects of comparison rather than as the actors of the requirement, so no subject-verb mismatch occurs. The subject-verb pair is appropriate to the entity described.

**Coding rationale:** System and achieve performance appear appropriate; precise reason for the dataset label is unresolved.
