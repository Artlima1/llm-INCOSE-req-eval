# RQ2 — R27 (Explicit Conditions): qualitative error audit - hardest

Source: existing zero-shot Claude Haiku results, original and rewritten requirement reports. The audit includes all 62 available R27 misclassifications (58 FP, 4 FN), not the additional 10 errors in File 1, for which explanations are unavailable. Positive class = violation. Each error receives one primary category based on the model’s stated explanation; categories can overlap conceptually. This is a descriptive, single-reviewer analysis against dataset labels, not independent relabeling.

INCOSE Guide to Writing Requirements, v4 (1 July 2023), §4.7.1, pp. 96–97: conditions should be explicit when applicable; if multiple actions share a condition, repeat the condition in separate requirements.

| Category | Interpretation                                               | Originals | Rewrites | Total |
| -------- | ------------------------------------------------------------ | --------: | -------: | ----: |
| A        | Missing/additional applicability conditions                  |         4 |        5 |     9 |
| B        | Underspecified stated condition                              |         8 |        6 |    14 |
| C        | Conflation with other quality criteria                       |        16 |        6 |    22 |
| D        | Vague feasibility/escape qualifiers                          |         6 |        3 |     9 |
| E        | Structural or alternative-condition ambiguity                |         3 |        1 |     4 |
| F        | Shared trigger across multiple actions                       |         1 |        2 |     3 |
| G        | Explicit alternative triggers; unresolved label disagreement |         1 |        0 |     1 |

## Case-by-case coding

### Originals — c7efefce-883a-4740-a43e-d302fa89d58e (FP, C)

**Requirement:** It must power up quickly once commanded.

**LLM explanation:** The requirement uses the condition "once commanded" but does not state explicitly what "quickly" means (no measurable threshold, time bound, or defined reference), so the applicability of the timing condition must be inferred from context. "Quickly" is also vague. Under R27, conditions should be stated explicitly rather than left to inference, so the requirement does not comply.

**Coding rationale:** Treats the missing quantitative meaning of quickly as a conditional applicability problem, despite an explicit command trigger.

### Originals — a3a1bf3b-0303-4182-be29-22bec454ab59 (FP, D)

**Requirement:** Normally, a self-test should be performed at power-up.

**LLM explanation:** The requirement uses the vague qualifier "Normally" to introduce a condition under which the self-test applies, without stating what the normal conditions are or when the test is not performed. Applicability is left to be inferred from context, which violates R27's requirement to state conditions' applicability explicitly. Additionally, "should" is non-binding wording, which compounds the ambiguity.

**Coding rationale:** Flags the vague qualifier normally.

### Originals — 650a536c-7913-4866-8ce0-897a70500b0f (FP, D)

**Requirement:** The Automated Machine shall install lids on Jars about every 30, when it can.

**LLM explanation:** The requirement uses vague, context-dependent conditional language: "about every 30" gives no unit (seconds? jars? minutes?) and no tolerance, and "when it can" leaves the applicability condition undefined, so the reader must infer when the machine is expected to act. R27 requires conditions' applicability to be stated explicitly rather than inferred from context. "When it can" is a non-explicit condition that violates this rule. The requirement therefore fails R27.

**Coding rationale:** Flags the feasibility escape clause when it can; unit ambiguity is secondary.

### Originals — 1f287860-3f01-487f-a2c7-10096664a147 (FP, D)

**Requirement:** The jar's position should not move on the conveyer belt during lid installation, if possible.

**LLM explanation:** The requirement uses the vague qualifier "if possible" to express a condition under which the jar should not move. It does not state explicitly when or under what conditions the constraint applies or what happens if it is not possible. Applicability is left for the reader to infer, which violates the rule requiring conditions to be stated explicitly rather than inferred from context.

**Coding rationale:** Flags the escape clause if possible.

### Originals — e5069573-c237-468f-b452-f70083d39393 (FP, C)

**Requirement:** Lids shall be installed on the Jars with a torque consistent with the jar size and material such that the jar is not broken,

**LLM explanation:** Rule R27 requires conditions' applicability to be stated explicitly rather than inferred from context. The requirement uses vague, context-dependent conditions: the torque is "consistent with the jar size and material" without specifying any torque values, ranges, or a reference table defining which torque applies to which jar size/material; "a good seal is established" and "easily remove" are undefined, leaving the applicability of the conditions to be inferred. The conditional logic (what applies to which jar and under which circumstances) is not stated explicitly. This violates R27.

**Coding rationale:** Treats missing torque values or mapping by jar characteristics and vague acceptance criteria as conditional applicability.

### Originals — 7b90354f-af26-473d-972b-9d788936e520 (FP, B)

**Requirement:** The Robot shall be available to install lids on Jars during the normal operating shifts (year-round).

**LLM explanation:** The requirement states its applicability condition as "during the normal operating shifts (year-round)". The phrase "normal operating shifts" is not defined in the requirement or any glossary, so the actual time window the robot must be available is left to be inferred from context. What counts as a "normal" shift versus an abnormal one, and how many shifts or hours that covers, is not explicit. The "year-round" qualifier also adds ambiguity about whether it covers holidays or shutdowns. Because the applicability condition relies on undefined context rather than being stated explicitly, the requirement violates R27.

**Coding rationale:** Demands a definition of the explicitly named normal operating shifts.

### Originals — cca06278-76b2-421e-a6ac-15bcf0e7c40a (FP, B)

**Requirement:** The Robot Lid Installer shall install lids on all of the jars every shift.

**LLM explanation:** Rule R27 requires conditions of applicability to be stated explicitly rather than inferred from context. The requirement says "install lids on all of the jars every shift." The temporal condition "every shift" is vague: it does not define what constitutes a shift or whether it applies to all shifts equally, and "all of the jars" depends on context (which jars, which line, which batch) that is not stated. The applicability of the action is therefore left to be inferred from context, so the requirement violates R27.

**Coding rationale:** Treats every shift as an underspecified time condition.

### Originals — b989f181-633f-498f-b5a7-aedeadfefe06 (FP, D)

**Requirement:** The LIR should monitor its health and status frequently and shall report its health and status about every 60 (when it can).

**LLM explanation:** The requirement uses the vague conditional "when it can" to qualify the reporting obligation, leaving the applicability of the 60-cycle reporting undefined. It does not state the conditions under which reporting is excused (e.g., what state prevents reporting, what happens otherwise), so the applicability must be inferred from context. Additionally, "frequently" and "about every 60" (no unit) are imprecise, but the core R27 violation is the implicit, undefined condition "when it can."

**Coding rationale:** Flags when it can as an undefined feasibility exception.

### Originals — df6298aa-b108-4ac0-bf73-3d6b883dadf5 (FP, B)

**Requirement:** The LIR must report changes in state or status immediately.

**LLM explanation:** The requirement states that the LIR must report changes in state or status "immediately." The rule R27 concerns stating the applicability of conditions explicitly rather than leaving it to be inferred. Here, the requirement does not define which state or status changes trigger reporting, under what conditions, or what "immediately" means (e.g., a time bound or triggering event). Applicability of the reporting obligation is therefore left to inference from context. This is a violation of R27. (Note: the glossary section is absent, so no supporting definition for LIR or immediately is provided.)

**Coding rationale:** Demands a definition of which state/status changes trigger reporting; immediately is also criticized.

### Originals — ccf3541e-cc42-4905-b8fd-0441131f15ff (FP, C)

**Requirement:** The LIR shall execute all commands received quickly, and it should report when it has completed any command as soon as possible.

**LLM explanation:** The requirement uses "quickly" and "as soon as possible" without defining any quantitative timing or explicit conditions under which these apply. The applicability of the timing constraint is left to inference from context (what counts as "quickly" or "as soon as possible" is not stated), rather than being stated explicitly. Under Rule R27, conditions of applicability should be explicit, so this sentence violates the rule. The requirement does not specify the trigger or the scope of the conditional behavior beyond vague timing terms.

**Coding rationale:** Treats vague performance timing (quickly, as soon as possible) as missing applicability.

### Originals — 9ff2d065-4aac-4fad-bec1-fef28b461e5a (FP, A)

**Requirement:** Shutdown shall occur automatically.

**LLM explanation:** The requirement states that shutdown shall occur automatically but does not state the condition(s) that trigger the shutdown (e.g., overtemperature, loss of signal, fault detected). The applicability of the automatic shutdown is left to be inferred from context, which violates the rule requiring conditions to be stated explicitly.

**Coding rationale:** Requests an unstated shutdown trigger; the concern is plausible despite the dataset label.

### Originals — 6a12dc57-f406-410b-b5ba-a1226e449bc0 (FP, B)

**Requirement:** The LIR shall operate in the presence of any electro magnetic emissions.

**LLM explanation:** The requirement states a condition ("in the presence of any electro magnetic emissions") but leaves its applicability vague: "any" emissions is not bounded by frequency, amplitude, source, or the operating context in which the condition applies. The reader must infer which emissions are in scope and what the LIR's operating environment is. Rule R27 requires conditions' applicability to be stated explicitly rather than inferred from context, so this condition is not explicitly defined and the requirement violates the rule.

**Coding rationale:** Demands bounds for the stated electromagnetic-emission condition.

### Originals — ffe148e6-4370-4da5-ac1d-50c029645398 (FP, B)

**Requirement:** The LIR shall be able to work after being shipped in shipping crates exposed to the shipping environment for approximately 24.

**LLM explanation:** The requirement states a condition (after being shipped in crates exposed to the shipping environment), but the duration is incomplete: "for approximately 24" lacks a unit (hours, days, months?) and the shipping environment is not explicitly defined in the requirement itself. The applicability of the condition is therefore left to inference rather than stated explicitly, and "approximately" adds vagueness. This violates the rule requiring conditions' applicability to be stated explicitly.

**Coding rationale:** Criticizes an explicitly stated shipping exposure condition for an undefined environment and missing duration unit.

### Originals — 68d19f97-e3dc-4de6-8655-257aa70abe28 (FP, C)

**Requirement:** It should be able to operate within the space provided within the work area.

**LLM explanation:** The requirement relies on an implicit condition: "the space provided within the work area" is not defined. It does not state explicitly what the space dimensions are, where they are specified, or under what conditions operation must occur, so applicability must be inferred from context. This violates R27, which requires conditions to be stated explicitly rather than left to inference.

**Coding rationale:** Treats undefined work-area dimensions as applicability.

### Originals — 39f61d05-0b60-4770-b765-7c6dff722a72 (FP, A)

**Requirement:** Anyone within the production facility should be able to move the robot.

**LLM explanation:** Rule R27 requires conditions of applicability to be stated explicitly rather than inferred from context. The requirement "Anyone within the production facility should be able to move the robot" leaves the applicable conditions undefined: it does not state under what operating conditions or modes the robot may be moved (e.g., robot powered, in manual mode, safety interlocks engaged), nor what "within the production facility" precisely covers (zones, times, authorization). Applicability is left to be inferred from context, so it violates R27.

**Coding rationale:** Requests additional operational modes and authorization conditions for moving a robot.

### Originals — 973a99b9-a002-4e39-b44c-f1f5582935fc (FP, C)

**Requirement:** The LIR shall be capable of installing lids on the jars located on the conveyer belt through the opening.

**LLM explanation:** Rule R27 concerns stating conditions' applicability explicitly rather than leaving it to inference. The requirement describes a capability ("capable of installing lids") with a condition on the jars (located on the conveyor belt) and a method ("through the opening"). The condition of applicability is stated: jars on the conveyor belt, installation through the opening. However, "the opening" is an undefined reference (which opening?), and the conditions under which the capability applies (e.g., jar size, lid type, belt speed) are not stated, so some applicability must be inferred from context. The requirement mostly states its conditions explicitly, but the ambiguous reference "the opening" leaves applicability partially inferred. This is a borderline case; the violation is minor and mainly stems from vague referencing rather than an implicit conditional.

**Coding rationale:** Acknowledges conveyor-belt scope but flags the undefined opening and extra parameters.

### Originals — 50bdac20-536a-40be-94ea-3c421cf97bda (FP, B)

**Requirement:** The LIR shall shutdown as fast as possible whenever any failure is detected.

**LLM explanation:** The requirement uses "whenever any failure is detected" as its condition, which is reasonably explicit about when the behavior applies. However, "any failure" is not defined. It is unclear whether it covers all failure types or only specific ones, and "as fast as possible" is an unbounded, non-quantified term. The applicability of the shutdown behavior is therefore left partly to inference about what counts as a failure. Under R27 this condition scope is not stated explicitly, so the requirement violates the rule.

**Coding rationale:** Acknowledges whenever any failure is detected but demands a definition of failure types.

### Originals — a10ef9da-d244-4769-9b57-cf5624ef9f75 (FP, B)

**Requirement:** The LIR shall report all system failures as soon as they occur, if detected.

**LLM explanation:** The requirement contains a conditional clause, "if detected", but it does not state explicitly what detection mechanism or responsible party applies, nor what happens when a failure is not detected. The applicability of the condition is left to inference from context (e.g., which failures are detectable, by what means, and whether the LIR must report undetected failures). The phrase "as soon as they occur" also lacks a defined timing bound. This leaves the condition's applicability implicit, violating R27's requirement to state conditions' applicability explicitly.

**Coding rationale:** Questions the explicit if detected condition, detection mechanism and responsibility.

### Originals — 24e2ac56-e6da-42f5-88cd-747a64011592 (FN, G)

**Requirement:** The LIR shall automatically stop operations when someone enters the room or motion is detected within the room.

**LLM explanation:** The requirement states its triggering conditions explicitly: "when someone enters the room" or "motion is detected within the room." The applicability of the stop behavior is clearly stated rather than left to be inferred. Minor vagueness exists (e.g., "LIR" is presumably defined elsewhere, and "operations" is not specified), but these concern clarity of terms rather than whether the condition's applicability is explicit. The condition itself is stated directly, so the rule is satisfied.

**Coding rationale:** Accepts two explicitly stated alternative triggers for one action; the exact rationale for the positive label remains unclear.

### Originals — a5399c8c-6f12-47ae-905c-f48711427dbb (FP, C)

**Requirement:** The LIR shall try to limit noise so as not to hurt people’s ears, as much as possible.

**LLM explanation:** The requirement relies on vague, context-dependent applicability ("try to", "as much as possible", "so as not to hurt people's ears") without explicitly stating the conditions, the noise threshold, the operating scenarios, or the measurable limit under which compliance applies. Applicability is left to be inferred from context, which violates the explicit conditions rule (R27).

**Coding rationale:** Treats vague noise limits and unmeasurable mitigation criteria as conditional applicability.

### Originals — 24ae9455-3891-436d-8ffa-98fc1806cba9 (FP, A)

**Requirement:** Failures shouldn't occur no less than about 90 days.

**LLM explanation:** The requirement uses vague, imprecise conditions ("shouldn't occur", "no less than about 90 days") and does not explicitly state the applicability of the condition: which failures, under what operating conditions, for which system or component, and over what measurement period. The applicability of the 90-day threshold must be inferred from context, and "about" makes the threshold itself indeterminate. This violates the rule requiring explicit statement of conditions' applicability.

**Coding rationale:** Requests failure scope and operating conditions for a general reliability-frequency statement.

### Originals — 951c8182-767c-404d-9cf2-f9e2dfac649e (FP, B)

**Requirement:** After being dropped exactly 4 feet onto a reasonably hard surface, damage should be minimal.

**LLM explanation:** The requirement states a condition (drop of exactly 4 feet onto a reasonably hard surface), but the phrase "reasonably hard surface" is vague and leaves the applicability of the condition to be inferred from context. Which surface qualifies is not defined explicitly, and "damage should be minimal" is not quantified, so the outcome is also left to interpretation. The condition's applicability is therefore not stated explicitly, which violates R27.

**Coding rationale:** Demands a precise definition of the explicitly stated drop-surface condition.

### Originals — 93652f3e-a880-407d-b83a-1b4cef84fb64 (FP, C)

**Requirement:** The LIR shall be packaged such that the packaging is within acceptable shipping crate size and weight limits.

**LLM explanation:** The requirement refers to "acceptable shipping crate size and weight limits" without stating what those limits are or where they are defined (no numeric values, no referenced standard or document, no specified crate). Applicability of the condition is left to be inferred from context, which violates R27's requirement to state conditions' applicability explicitly.

**Coding rationale:** Treats undefined shipping dimensions and weight limits as conditional applicability.

### Originals — 5ca5b32c-3aef-4c4f-a7d0-4d9e7ba57c27 (FP, D)

**Requirement:** All applicable EPA, OSHA, and FDA requirements shall be complied with, when reasonably achievable.

**LLM explanation:** The requirement relies on "All applicable EPA, OSHA, and FDA requirements" without stating which requirements are applicable or how applicability is determined. Applicability is left to be inferred from context, and "when reasonably achievable" is a vague qualifier that gives no explicit condition for when compliance applies. This violates the rule requiring conditions' applicability to be stated explicitly.

**Coding rationale:** Flags the feasibility qualifier when reasonably achievable, as well as undefined regulatory scope.

### Originals — 93bb20dd-e53d-468c-b352-7808f479b781 (FP, C)

**Requirement:** The design shall utilize COTS products to the maximum.

**LLM explanation:** The requirement says the design shall use COTS products "to the maximum" without stating the condition or scope under which this applies (e.g., which subsystems, what constraints, what threshold or metric defines the maximum). The applicability of the requirement is left to be inferred from context, which violates the Explicit Conditions rule. The vague phrase "to the maximum" also has no explicit bound.

**Coding rationale:** Treats to the maximum and its missing metric or scope as applicability.

### Originals — 8919afd1-db7d-4c8b-b3ba-3e2c8266323f (FP, C)

**Requirement:** The system shall operate within operational charts.

**LLM explanation:** The requirement refers to "operational charts" as the conditions under which the system shall operate, but it never states what these charts are or where they are defined. The applicability of the condition must be inferred from context, which violates the rule requiring conditions' applicability to be stated explicitly. No glossary section is provided to clarify the term.

**Coding rationale:** Treats undefined chart reference as a condition problem.

### Originals — bee79059-bbfc-486c-b801-6807b5264cc1 (FP, C)

**Requirement:** The system shall be intuitive and easy-to-use.

**LLM explanation:** Rule R27 requires conditions' applicability to be stated explicitly rather than left to inference from context. The requirement "The system shall be intuitive and easy-to-use" contains no condition, trigger, or scope at all, so there is no conditional applicability to make explicit. However, the vague terms "intuitive" and "easy-to-use" leave the actual criteria and the context in which they apply entirely to inference. Under R27's spirit, the requirement fails to state explicitly under what conditions or for which users/operations ease-of-use applies. This is a violation of the rule as applied to this requirement.

**Coding rationale:** Acknowledges there is no condition but flags vague usability criteria.

### Originals — f2665b26-dcca-4dd2-b639-6483dcf3d894 (FP, E)

**Requirement:** ".....If the accuracy of temperature difference is not yet or or not more guaranteed

**LLM explanation:** The requirement states a condition ("If the accuracy of temperature difference is not yet or or not more guaranteed") but the condition is malformed: "not yet or or not more" is garbled with a duplicated "or" and an unclear phrase ("not more guaranteed"). The sentence also has no stated consequence or required behavior, so the applicability of the condition cannot be determined explicitly. The applicability is left ambiguous and must be inferred, violating R27.

**Coding rationale:** Flags a malformed if clause and missing consequence.

### Originals — f9481c2f-7518-4a29-96e6-f7420f3fa559 (FP, C)

**Requirement:** User Need: Must have non-inferior performance compared to closest competitive options

**LLM explanation:** The requirement states "non-inferior performance compared to closest competitive options" without explicitly defining which performance metrics, which competitive options are the "closest" (no named products, set, or selection criteria), or the conditions/operating context under which the comparison applies. Applicability is left to be inferred from context, which violates R27's requirement to state conditions' applicability explicitly.

**Coding rationale:** Treats an undefined comparison metric and competitors as applicability.

### Originals — 7de38575-1ad5-4ee1-ba69-324abebfb356 (FP, C)

**Requirement:** Requirements that encompass everything... ie xxx needs to fulfil requirements inclusive but not limited to abc

**LLM explanation:** The requirement is vague and does not state its conditions or applicability explicitly. "Requirements that encompass everything... ie xxx needs to fulfil requirements inclusive but not limited to abc" leaves the scope undefined: it does not identify which system or entity must comply, under what conditions, or which requirements apply. "xxx" is a placeholder and "inclusive but not limited to abc" is open-ended, so applicability must be inferred from context. This violates R27.

**Coding rationale:** Treats an open-ended requirements scope and placeholder entity as conditional applicability.

### Originals — 98f1da4e-22de-4c43-b2a4-735f61b8a4c7 (FP, C)

**Requirement:** the system shall not exceed a 0.13E-4 lcl 95% c.l. and 1E-3 ucl 95% c.l.

**LLM explanation:** The requirement states limits (a 0.13E-4 lower confidence limit and 1E-3 upper confidence limit at 95% confidence level) but does not explicitly state the condition or context under which these limits apply (e.g., which quantity is being bounded, what operating conditions, time period, or measurement basis). The applicability of the bounds is left to be inferred. The bounds are also ambiguous as to whether they are a single range or two separate thresholds. Applicability is not made explicit, so the requirement violates R27.

**Coding rationale:** Treats an unspecified bounded quantity and measurement context as applicability.

### Originals — b4ef3b31-4301-491f-ba1f-f462ab196209 (FP, A)

**Requirement:** The system shall check for data errors.

**LLM explanation:** The requirement says the system shall check for data errors but does not state the conditions under which the check applies (e.g., when data is received, stored, or processed), nor what types of data errors are in scope. The applicability of the check is left to be inferred from context, which violates R27's requirement to state conditions' applicability explicitly.

**Coding rationale:** Requests additional triggering events for the general data-error checking obligation.

### Originals — 32a9991f-8a93-4860-96d1-de886d2f592a (FP, E)

**Requirement:** The LED display shall show a time in 12-hour or 24-hour fomat

**LLM explanation:** The requirement offers a choice between 12-hour and 24-hour formats but does not state the condition that determines which format applies (e.g., user selection, mode, or setting). Applicability of each format is left to be inferred from context, which violates the rule requiring conditions to be explicit. (Minor typo "fomat" also present, but the rule concern is the unstated condition.)

**Coding rationale:** Treats alternative display formats as requiring an explicit selection criterion.

### Originals — 71964fa7-ddce-4a32-9dfd-de713cef65e4 (FP, C)

**Requirement:** When the system is charging, addtl. user features are not available.

**LLM explanation:** The requirement states a condition explicitly ("When the system is charging") and a consequence ("additional user features are not available"). However, the applicability of the restriction is left vague: "addtl. user features" is not defined, so it is unclear which features are unavailable, and the abbreviation "addtl." is informal. The condition itself is explicit, but the scope of what it applies to is inferred from context rather than stated explicitly. This leaves applicability to be inferred, which violates R27.

**Coding rationale:** Acknowledges the charging condition but flags undefined additional user features.

### Originals — 9aa6617f-0eb3-4a3e-8a97-a67b1e93bdfa (FP, C)

**Requirement:** The system shall be portable and waterproof.

**LLM explanation:** The requirement states "portable and waterproof" without specifying the conditions under which these properties apply (e.g., immersion depth, duration, water pressure, or what "portable" means in terms of weight or size). The applicability of these conditions is left to be inferred from context rather than stated explicitly, which violates R27 (Explicit Conditions). No glossary section is present to supply the missing conditions.

**Coding rationale:** Treats missing waterproofing and portability performance criteria as conditional applicability.

### Originals — 27fc318e-bef6-4fcc-8baf-bb8e3c824be2 (FP, E)

**Requirement:** The system shall have an alarm feature so that the user can wake up on time (and the user must be able to change the volume of the alarm, etc.).

**LLM explanation:** The requirement states conditions vaguely and leaves applicability to inference. "so that the user can wake up on time" is a purpose clause, not an explicit condition, and it does not state when the alarm must trigger or what "on time" means. The parenthetical "(and the user must be able to change the volume of the alarm, etc.)" is an open-ended, non-explicit condition: "etc." leaves the set of adjustable settings undefined, and it is unclear whether the volume requirement is conditional or unconditional. The applicability of these conditions is left to be inferred from context, which violates R27.

**Coding rationale:** Confuses purpose/open-ended clauses and an unspecified alarm trigger with applicability.

### Originals — 73140c6c-faa9-448d-bf97-15b583feda2f (FP, D)

**Requirement:** The system shall cost less than $1 USD, if possible.

**LLM explanation:** The requirement attaches a condition, "if possible," without defining when or how the condition applies. Applicability of the requirement is left to the reader's judgment, which is exactly what Rule R27 prohibits. It also makes the cost target effectively optional with no criteria for determining feasibility, so the conditional's scope is inferred rather than stated explicitly.

**Coding rationale:** Flags cost target qualified by if possible.

### Originals — a2a32194-c0b0-4166-ba6a-a1a88899c930 (FN, F)

**Requirement:** In the event of a fire detection: • Power to electromagnetic magnetic fire door catches shall be turned off. • Security entrances shall be set to Free_Access_Mode. • Fire escape doors shall be unlocked

**LLM explanation:** The requirement states its triggering condition explicitly ("In the event of a fire detection") and applies it to all three actions. The condition's applicability is not left to inference from context. The rule concerns explicit condition statement, not other quality issues such as "electromagnetic magnetic" redundancy, bullet formatting, or ambiguity of "fire detection" (which is a vocabulary/precision concern rather than an implicit-applicability one). Therefore it complies with R27.

**Coding rationale:** Accepts a single fire-detection trigger shared across three actions; overlooks the guide’s separate-statement guidance.

### Originals — baa0a35d-4cf6-476f-a7e2-5bc22d99c2b5 (FP, C)

**Requirement:** The System shall limit arsenic contamination in the drinking water to allowable levels.

**LLM explanation:** The requirement refers to "allowable levels" without defining or referencing the specific limit, standard, or regulation that establishes them. The applicability of the threshold is left to be inferred from context (e.g., which standard applies, which jurisdiction, what concentration). Stating the explicit numeric limit or citing the governing standard would make the condition explicit. Therefore the requirement violates R27 (Explicit Conditions).

**Coding rationale:** Treats undefined contamination thresholds or standard references as applicability.

### Rewrites — 1910de0a-054a-407d-b782-ae3ade769935 (FP, C)

**Requirement:** The LIR shall use facility power with standard power connectors.

**LLM explanation:** Rule R27 requires conditions of applicability to be stated explicitly rather than inferred from context. The requirement states an unconditional obligation ("shall use facility power with standard power connectors") and contains no conditional clause (e.g., "if", "when", "while") whose applicability must be inferred. However, it relies on undefined terms: "facility power" and "standard power connectors" are not specified (no voltage, frequency, phase, or connector standard), so the applicability of the requirement to specific power sources and connector types must be inferred from context. This leaves the scope of the requirement implicit, which conflicts with the spirit of explicitly stating applicability. Because the requirement's applicability relies on contextual inference rather than being stated explicitly, it does not comply with R27.

**Coding rationale:** Acknowledges an unconditional obligation but flags undefined power and connector specifications.

### Rewrites — 1f287860-3f01-487f-a2c7-10096664a147 (FP, D)

**Requirement:** The jar's position should not move on the conveyor belt during lid installation, if possible.

**LLM explanation:** The requirement hedges with "if possible," leaving the condition under which the jar must hold position undefined. It does not state explicitly when or under what circumstances the constraint applies; applicability is left to the reader's inference about feasibility. This violates R27, which requires conditions' applicability to be stated explicitly rather than inferred from context.

**Coding rationale:** Flags the feasibility escape clause if possible.

### Rewrites — 24ae9455-3891-436d-8ffa-98fc1806cba9 (FP, A)

**Requirement:** The system shall not experience failures more frequently than once every 90 days.

**LLM explanation:** The requirement states a frequency limit on failures (no more than once every 90 days) without specifying the conditions under which it applies, such as operating modes, environmental conditions, or what constitutes a failure. Applicability is left to be inferred from context. It is also a general, unconditioned statement, so there is no explicit condition to evaluate. Under R27, which requires conditions' applicability to be stated explicitly, the requirement does not state any applicable conditions and therefore leaves applicability to inference. This is a violation, though the rule is arguably only triggered if a condition is implied, and here the requirement is unconditional and so the concern is that the scope (e.g., "under nominal operation") is implicit.

**Coding rationale:** Explicitly recognizes an unconditional frequency statement but demands operational conditions.

### Rewrites — 32a9991f-8a93-4860-96d1-de886d2f592a (FP, E)

**Requirement:** The LED display shall show the time in 12-hour or 24-hour format.

**LLM explanation:** Rule R27 requires that conditions' applicability be stated explicitly rather than left to inference. The requirement offers a choice between 12-hour and 24-hour format but does not state the condition under which each format applies (e.g., user setting, locale, or mode). It is unclear whether the display must support both formats simultaneously, select one via a setting, or use one fixed format, and the selection criterion is left to be inferred from context. This is an implicit conditional/applicability gap, so the requirement violates R27.

**Coding rationale:** Treats alternative display formats as requiring a selection condition.

### Rewrites — 333a1916-740b-447d-bd84-2e62ed8b067e (FP, B)

**Requirement:** The LIR shall be able to install lids in the normal operating environment.

**LLM explanation:** The requirement states the capability (install lids) and gives a condition ("in the normal operating environment"), so applicability is at least stated. However, "normal operating environment" is undefined and vague; the requirement does not explicitly define what conditions constitute that environment, leaving its applicability to be inferred from context. Under R27, conditions should be stated explicitly rather than left to inference, so this is a violation.

**Coding rationale:** Demands a definition of the explicitly stated normal operating environment.

### Rewrites — 50bdac20-536a-40be-94ea-3c421cf97bda (FP, B)

**Requirement:** The LIR shall shutdown within 30 seconds whenever any failure is detected.

**LLM explanation:** The requirement uses the condition "whenever any failure is detected," which is vague: "any failure" is not defined, so the applicability of the shutdown behavior depends on what the reader infers counts as a failure. The condition is not stated explicitly (no defined failure set or reference to a list of failure modes), leaving applicability to context. This violates R27's call for explicit condition applicability.

**Coding rationale:** Demands a definition of any failure despite an explicit triggering event.

### Rewrites — 5ca5b32c-3aef-4c4f-a7d0-4d9e7ba57c27 (FP, D)

**Requirement:** The project manager shall ensure that all applicable EPA, OSHA, and FDA requirements are complied with, when reasonably achievable.

**LLM explanation:** The requirement hinges on "all applicable EPA, OSHA, and FDA requirements" without stating how applicability is determined (no reference to a regulation list, project scope, or applicability criteria), leaving the scope to be inferred from context. It also uses the vague qualifier "when reasonably achievable," which makes the condition under which compliance is required undefined and not explicitly stated. This violates the rule requiring conditions' applicability to be stated explicitly rather than inferred.

**Coding rationale:** Flags when reasonably achievable and undefined regulatory scope.

### Rewrites — 5cdfa5c5-6abf-419f-acb8-468a12616792 (FP, A)

**Requirement:** The LHS and JHS shall be able to install the lid on the supplied jars.

**LLM explanation:** The requirement states the capability ("shall be able to install the lid") for the LHS and JHS on "the supplied jars" but does not state the conditions under which this applies (e.g., jar size range, lid type, environmental conditions, whether it must be done automatically or manually, or what 'supplied' refers to). The applicability of the capability is left to be inferred from context, which violates R27's requirement to state conditions explicitly. Note the requirement does not contain an explicit conditional clause at all, so it is not a case of explicitly stated conditions being present.

**Coding rationale:** Requests extra operational/environmental conditions for a stated capability.

### Rewrites — 650a536c-7913-4866-8ce0-897a70500b0f (FP, A)

**Requirement:** The Automated Machine shall install lids on jars every 30 seconds.

**LLM explanation:** The requirement states a timing condition ("every 30 seconds") but leaves its applicability ambiguous. It does not specify whether the 30-second cycle applies continuously during operation, only when jars are present, after a start signal, or under specific operating modes, nor what happens during faults or idle periods. The applicability of the condition must be inferred from context, which violates R27's requirement to state conditions' applicability explicitly.

**Coding rationale:** Requests additional states, start signals or fault exceptions for a periodic obligation.

### Rewrites — 73140c6c-faa9-448d-bf97-15b583feda2f (FP, D)

**Requirement:** The system shall cost less than $1 USD, if possible.

**LLM explanation:** The requirement attaches a condition, "if possible", whose applicability is left undefined. It does not state when or under what circumstances the system must cost less than $1 USD, nor what happens if the condition is not possible. Applicability is therefore left to be inferred from context, which violates R27 (Explicit Conditions).

**Coding rationale:** Flags the feasibility qualifier if possible.

### Rewrites — 7b90354f-af26-473d-972b-9d788936e520 (FP, B)

**Requirement:** The Robot shall be available to install lids on Jars during the normal operating shifts year-round.

**LLM explanation:** Rule R27 requires conditions' applicability to be stated explicitly rather than left to inference. The requirement's condition ("during the normal operating shifts year-round") relies on undefined context: "normal operating shifts" is not defined in the requirement or glossary (no glossary section is provided), so the actual time periods/applicability of availability cannot be determined without inference. "Year-round" is also somewhat explicit, but "normal" shifts are left to context. This leaves applicability to be inferred, violating R27.

**Coding rationale:** Requires a definition of explicitly named operating shifts.

### Rewrites — 7de38575-1ad5-4ee1-ba69-324abebfb356 (FP, C)

**Requirement:** The System shall fulfill all requirements, including but not limited to those specified in Requirements Document 19-26 and those pertaining to Abstract Base Classes. For detailed descriptions of complex behaviors, refer to the diagrams and models provided in Requirements Document 19-26.

**LLM explanation:** The requirement leaves its applicability vague. "All requirements, including but not limited to those specified in Requirements Document 19-26 and those pertaining to Abstract Base Classes" does not state which requirements apply or under what conditions; "those pertaining to Abstract Base Classes" is undefined and forces the reader to infer scope from context. "Complex behaviors" are also not identified, so it is unclear which diagrams and models govern which behavior. Applicability is therefore left to inference, violating R27.

**Coding rationale:** Treats open-ended requirement and document references as an applicability problem.

### Rewrites — 8919afd1-db7d-4c8b-b3ba-3e2c8266323f (FP, C)

**Requirement:** The system shall operate within the parameters defined in Operational Chart A38.

**LLM explanation:** The requirement refers to "the parameters defined in Operational Chart A38" without stating which parameters, which operating conditions or modes the constraint applies to, or when it applies. Applicability of the condition is left to be inferred from an external document rather than stated explicitly in the requirement. This leaves the conditional scope implicit, so it violates R27.

**Coding rationale:** Treats the expressly referenced Operational Chart A38 as insufficient contextual scope.

### Rewrites — 93bb20dd-e53d-468c-b352-7808f479b781 (FP, C)

**Requirement:** The design shall utilize commercial off-the-shelf (COTS) products for at least 50% of components.

**LLM explanation:** The requirement states a condition on the design (at least 50% of components must be COTS products) with a clear quantitative threshold. However, it does not state the scope or basis of the percentage: it is unclear whether "components" means all components, hardware only, software modules, or a specific subsystem, and whether the 50% is by count or by cost/mass. Applicability is therefore left to be inferred from context, which violates the requirement to state conditions' applicability explicitly.

**Coding rationale:** Treats the basis of an explicit COTS percentage as applicability.

### Rewrites — 9ff2d065-4aac-4fad-bec1-fef28b461e5a (FP, B)

**Requirement:** The system shall shut down automatically at the end of the shift.

**LLM explanation:** The requirement states a condition for the shutdown ("at the end of the shift") but leaves the applicability of that condition to context. It does not define which shift is meant (e.g., a specific shift schedule, a shift defined elsewhere, or a time value), nor does it state what "end of the shift" means operationally (e.g., a timestamp, a signal, or an operator-defined boundary). A reader must infer the shift's identity and boundary, so the condition's applicability is not explicit. This violates R27.

**Coding rationale:** Demands a definition of the explicitly identified end-of-shift trigger.

### Rewrites — a2a32194-c0b0-4166-ba6a-a1a88899c930 (FN, F)

**Requirement:** In the event of fire detection, power to electromagnetic magnetic fire door catches shall be turned off, security entrances shall be set to Free_Access_Mode, and fire escape doors shall be unlocked.

**LLM explanation:** The requirement states its condition explicitly ("In the event of fire detection") and the resulting actions are tied to that trigger. The applicability is clear: the actions apply when fire is detected. Some ambiguity exists (e.g., "fire detection" is not further defined, and it is unclear whether these actions apply to all fire doors or only certain zones), but the rule concerns stating applicability explicitly rather than leaving it to be inferred from context. The condition is stated directly, so the rule is satisfied.

**Coding rationale:** Accepts one fire-detection trigger shared across three actions.

### Rewrites — b989f181-633f-498f-b5a7-aedeadfefe06 (FP, C)

**Requirement:** The LIR shall monitor its health and status frequently and shall report its health and status approximately every 60 minutes (+/- 5 minutes) when offline.

**LLM explanation:** The requirement states an explicit condition for the periodic reporting behavior ("when offline") and gives a concrete interval (approximately 60 minutes, +/- 5 minutes). However, the first clause, "monitor its health and status frequently," uses the vague term "frequently" with no defined rate and no explicit condition or scope. Its applicability (always, or only in certain states) is left to inference. The rule concerns stating conditions' applicability explicitly, so this vague, unscoped monitoring clause is a partial violation, though the reporting clause itself is explicit.

**Coding rationale:** Acknowledges the offline reporting condition but flags vague monitoring frequency/scope.

### Rewrites — bee79059-bbfc-486c-b801-6807b5264cc1 (FP, B)

**Requirement:** The system shall be intuitive and enable trained professionals to create diagrams or models, achieving a System Usability Scale (SUS) score of at least 90 when performing these tasks.

**LLM explanation:** The requirement states a condition for the SUS score ("when performing these tasks"), but "these tasks" refers vaguely to creating diagrams or models without specifying which tasks, which diagram/model types, what scope, or under what operating conditions the target applies. Applicability of the condition is therefore left to be inferred from context rather than stated explicitly. The condition is also tied to "trained professionals" without defining training or the environment, so the applicability of the usability target is not explicit. This violates R27.

**Coding rationale:** Treats the stated usability-test condition (when performing these tasks) as insufficiently defined.

### Rewrites — c7efefce-883a-4740-a43e-d302fa89d58e (FP, A)

**Requirement:** The System shall power up within 2 minutes once commanded.

**LLM explanation:** The requirement uses the condition "once commanded" as its trigger, which is stated explicitly. However, the applicability of the 2-minute limit is not fully explicit: it does not specify the system state or starting condition from which power-up begins (e.g., powered off, standby, or a cold/warm start), nor the environmental or operating conditions under which the timing applies. A reader must infer that the power-up starts from an off or unpowered state and under nominal conditions. Because the conditions of applicability are left to context, the requirement does not fully comply with R27.

**Coding rationale:** Acknowledges once commanded but requires additional starting states and operating conditions.

### Rewrites — d44a13df-19f9-44d4-a755-e9990ef317da (FP, A)

**Requirement:** The detector shall achieve a probability of detection of 100%.

**LLM explanation:** Rule R27 requires that the conditions under which a requirement applies be stated explicitly rather than left to be inferred from context. The requirement states "The detector shall achieve a probability of detection of 100%" with no stated operating conditions (e.g., target type, range, signal-to-noise ratio, environment, or time frame) under which the 100% detection probability applies. The applicability of the performance claim is therefore left to inference from context. This is a violation of R27. (Separately, a 100% probability of detection is also unrealistically absolute, but the rule under evaluation concerns explicit conditions.)

**Coding rationale:** Requests operating conditions for an otherwise general detection-probability target.

### Rewrites — df6298aa-b108-4ac0-bf73-3d6b883dadf5 (FP, B)

**Requirement:** The Lid Installer Robot (LIR) must report changes in state or status immediately.

**LLM explanation:** The requirement states a condition-like timing ("immediately") but leaves its applicability unclear: it does not specify which changes in state or status trigger reporting, nor what "immediately" means (e.g., within a time bound). Applicability of the reporting obligation must be inferred from context, which violates R27. Ambiguous terms such as "changes in state or status" and "immediately" leave the condition's scope to interpretation.

**Coding rationale:** Demands a definition of which state/status changes trigger reporting; also criticizes immediately.

### Rewrites — ec8b15c1-5ca6-4c3d-b039-5a377fbc2e46 (FN, F)

**Requirement:** The LIR shall, when a system failure or loss of functionality occurs that results in the operation stopping for any reason, regardless of severity, log the failure, shut down safely, and report the occurrence of such events within 1 minute.

**LLM explanation:** The requirement states its applicability explicitly: the trigger condition is "a system failure or loss of functionality occurs that results in the operation stopping," and it explicitly extends this to "regardless of severity" and "for any reason." The conditions under which the behaviour applies are spelled out rather than left to the reader's inference. Minor vagueness (e.g., "system failure" not being defined, "operation stopping" scope) exists, but the rule concerns explicit statement of applicability, which is achieved here.

**Coding rationale:** Recognizes the explicit failure trigger but accepts three actions sharing it.

### Rewrites — f7a30de6-d74b-4e1f-9765-2f4477524b0d (FP, C)

**Requirement:** The component shall function properly under rain, snow, and temperatures from -5 to 45 °C, permanently.

**LLM explanation:** The requirement states conditions (rain, snow, temperatures from -5 to 45 °C) explicitly, with a numeric range and units. However, "function properly" is undefined, so the criterion of proper functioning is left to inference, and "permanently" is vague about the duration/applicability period. Rain and snow are also not quantified (intensity, duration). Under R27, the applicability of conditions is stated, but the vague qualifier "properly" and the ambiguous "permanently" leave the operating-condition applicability partly to inference. This is a borderline case, leaning toward a violation because the conditions under which the component must function properly are not fully explicit.

**Coding rationale:** Acknowledges explicit weather and temperature conditions but flags vague functioning and duration criteria.
