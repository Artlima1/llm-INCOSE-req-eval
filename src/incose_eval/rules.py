"""Registry of INCOSE rules evaluated by the graph (one node per rule)."""

from dataclasses import dataclass
from enum import Enum


class RuleCategory(str, Enum):
    """High-level categories grouping rules in the INCOSE Guide to Writing Requirements."""

    ACCURACY = "Accuracy"
    CONCISION = "Concision"
    NON_AMBIGUITY = "Non-ambiguity"
    SINGULARITY = "Singularity"
    COMPLETENESS = "Completeness"
    REALISM = "Realism"
    CONDITIONS = "Conditions"
    UNIQUENESS = "Uniqueness"
    ABSTRACTION = "Abstraction"
    QUANTIFIERS = "Quantifiers"
    TOLERANCE = "Tolerance"
    QUANTIFICATION = "Quantification"
    UNIFORMITY = "Uniformity of Language"
    MODULARITY = "Modularity"


@dataclass(frozen=True)
class RuleExample:
    """Labeled pass/fail example used to guide LLM evaluation in few-shot prompts."""

    requirement: str
    passed: bool
    explanation: str


@dataclass(frozen=True)
class Rule:
    """Immutable specification of a single INCOSE rule.

    `notes` provides clarifying guidance and edge-case exceptions injected by
    extended prompt strategies; `examples` holds balanced pass/fail few-shot cases.
    """

    id: str
    name: str
    category: RuleCategory
    description: str
    notes: str = ""
    examples: tuple[RuleExample, ...] = ()


# Complete catalog of the 42 INCOSE rules (R1-R42), ordered by ID.
# Each entry pairs the official rule definition with guidance notes and
# balanced PASS/FAIL examples for optional few-shot prompting.
RULES: list[Rule] = [
    Rule(
        id="R1",
        name="Structured Statements",
        category=RuleCategory.ACCURACY,
        description=(
            "Need statements and requirement statements must conform to one of "
            "the agreed patterns, resulting in a well-structured, complete statement "
            "(e.g. 'When <condition>, the <entity> shall <action> <object> <constraint>')."
        ),
        notes=(
            "Each requirement should match one agreed structural pattern with an "
            "explicit subject entity, 'shall', action verb, object, and any "
            "applicable condition or qualifying clauses."
        ),
        examples=(
            RuleExample(
                requirement="When signal X is received, the System shall set the signal_received bit within 2 seconds.",
                passed=True,
                explanation="Conforms to a clear condition-subject-shall-action-object-constraint pattern.",
            ),
            RuleExample(
                requirement="At sea state 1, the Radar_System shall detect targets at range out to 100 nautical miles.",
                passed=True,
                explanation="Follows the agreed pattern with explicit condition, entity, 'shall', action, object, and performance constraint.",
            ),
            RuleExample(
                requirement="Signal received bits need to be updated fast once signals arrive.",
                passed=False,
                explanation="Does not conform to a structured requirement pattern and lacks an explicit entity and 'shall'.",
            ),
            RuleExample(
                requirement="Detection of targets up to 100 nautical miles is required for sea state 1.",
                passed=False,
                explanation="Uses an unstructured passive phrasing instead of the standard entity-'shall'-action template.",
            ),
        ),
    ),
    Rule(
        id="R2",
        name="Active Voice",
        category=RuleCategory.ACCURACY,
        description=(
            "Use the active voice in the requirement statement with the "
            "responsible entity clearly identified as the grammatical subject."
        ),
        notes=(
            "Phrases such as 'shall be <past participle>' typically indicate passive "
            "voice. Even if the responsible entity appears at the end ('...by the "
            "System'), the statement still violates active voice."
        ),
        examples=(
            RuleExample(
                requirement="While in Operations_Mode, the System shall record Audio having the characteristics defined in ICD-01.",
                passed=True,
                explanation="Uses active voice with the responsible entity ('the System') as the grammatical subject.",
            ),
            RuleExample(
                requirement="During Login, the Accounting_System shall confirm the Customer_Identity within 2 seconds.",
                passed=True,
                explanation="Written in active voice with 'the Accounting_System' directly performing the action.",
            ),
            RuleExample(
                requirement="While in Operations_Mode, the Audio shall be recorded.",
                passed=False,
                explanation="Uses passive voice ('shall be recorded') and omits the responsible entity altogether.",
            ),
            RuleExample(
                requirement="During Login, the Identity of the Customer shall be confirmed by the Accounting_System.",
                passed=False,
                explanation="Still violates active voice ('shall be confirmed by') because the responsible entity is not the grammatical subject.",
            ),
        ),
    ),
    Rule(
        id="R3",
        name="Appropriate Subject-Verb",
        category=RuleCategory.ACCURACY,
        description=(
            "Ensure the subject and verb of the requirement statement are "
            "appropriate to the entity to which the statement refers."
        ),
        notes=(
            "The subject must be the entity at the appropriate architectural level "
            "(system, subsystem, etc.), not the user/operator or a characteristic "
            "of the entity. Avoid overly vague verbs such as 'support', 'process', "
            "'handle', 'track', 'manage', or 'flag' in requirement statements."
        ),
        examples=(
            RuleExample(
                requirement="The System shall display the Current_Time per Display Standard XYZ.",
                passed=True,
                explanation="The system entity is the subject and 'display' describes a specific action it performs.",
            ),
            RuleExample(
                requirement="The Engine shall maintain Fuel_Pressure between 40 psi and 50 psi during Cruise_Mode.",
                passed=True,
                explanation="Uses the subsystem entity as subject and an explicit, verifiable action verb.",
            ),
            RuleExample(
                requirement="The User shall be able to confirm the transaction.",
                passed=False,
                explanation="Places the user as the subject instead of specifying what the system shall do.",
            ),
            RuleExample(
                requirement="The System shall process data received from the External_Sensor.",
                passed=False,
                explanation="Uses the overly vague verb 'process' instead of a specific, verifiable action (e.g. receive, store, calculate, display).",
            ),
        ),
    ),
    Rule(
        id="R4",
        name="Defined Terms",
        category=RuleCategory.ACCURACY,
        description=(
            "Define all terms used within the need statement and requirement "
            "statement within an associated glossary and/or data dictionary."
        ),
        notes=(
            "Words with multiple shades of meaning depending on context lead to "
            "ambiguity. Define domain and technical terms uniquely in a project "
            "glossary, ontology, or data dictionary, and identify them consistently "
            "(e.g. capitalized/underscored like 'Current_Time')."
        ),
        examples=(
            RuleExample(
                requirement="The System shall display the Current_Time as defined in Display Standard XYZ.",
                passed=True,
                explanation="Uses the explicitly defined glossary term 'Current_Time' rather than an undefined phrase.",
            ),
            RuleExample(
                requirement="While in Normal_Operating_Mode, the Controller shall log each Fault_Code defined in Data Dictionary DD-04 within 100 ms.",
                passed=True,
                explanation="Uses standardized, glossary-defined terms ('Normal_Operating_Mode', 'Fault_Code') consistently.",
            ),
            RuleExample(
                requirement="The System shall display the current time as defined in Display Standard XYZ.",
                passed=False,
                explanation="Uses undefined 'current time', leaving time zone, format, and accuracy ambiguous.",
            ),
            RuleExample(
                requirement="The System shall alert the operator when an unusual condition occurs.",
                passed=False,
                explanation="Uses undefined terms ('operator', 'unusual condition') not grounded in a project glossary.",
            ),
        ),
    ),
    Rule(
        id="R5",
        name="Definite Articles",
        category=RuleCategory.ACCURACY,
        description=(
            "Use the definite article 'the' rather than the indefinite articles "
            "'a' or 'an'."
        ),
        notes=(
            "Indefinite articles ('a', 'an') are tantamount to saying 'any one of', "
            "creating ambiguity when referring to entities (e.g. 'a user' vs 'the User'). "
            "Exception: permissible when natural phrasing introduces no ambiguity "
            "(e.g. 'with an accuracy of less than 1 second')."
        ),
        examples=(
            RuleExample(
                requirement="The System shall display the Current_Time as defined in Display Standard XYZ.",
                passed=True,
                explanation="Uses the definite article 'the' to refer to the specific, defined concept.",
            ),
            RuleExample(
                requirement="The Navigation_System shall compute the Vehicle_Position with an accuracy of less than 1 meter.",
                passed=True,
                explanation="Uses 'the' for entities; 'an accuracy of less than 1 meter' is an explicitly allowed non-ambiguous phrasing.",
            ),
            RuleExample(
                requirement="The System shall provide a time display.",
                passed=False,
                explanation="Uses the indefinite article 'a', leaving ambiguous whether any one-off display or physical device suffices.",
            ),
            RuleExample(
                requirement="The Medical_Device shall notify a user within 2 seconds of an alarm.",
                passed=False,
                explanation="Uses 'a user' instead of identifying 'the' specific defined user role (e.g. Nurse, Doctor, or Patient).",
            ),
        ),
    ),
    Rule(
        id="R6",
        name="Common Units of Measure",
        category=RuleCategory.ACCURACY,
        description=(
            "When stating quantities, all numbers should have appropriate and "
            "consistent units of measure explicitly stated using a common "
            "measurement system in terms of the thing the number refers to."
        ),
        notes=(
            "Do not omit units or measurement systems (e.g. '30 degrees' without "
            "Celsius/Fahrenheit/Kelvin, or bare counts like 'at least 4' without "
            "stating of what). Do not mix measurement systems or inconsistent "
            "units for the same property-element pair."
        ),
        examples=(
            RuleExample(
                requirement="With power applied, the Circuit_Board shall maintain a temperature of less than 30 degrees Celsius.",
                passed=True,
                explanation="Explicitly states the quantity with its complete unit and measurement scale.",
            ),
            RuleExample(
                requirement="When powered on, the System shall establish communications per ICD-01 with at least 4 satellites in less than or equal to 10 seconds.",
                passed=True,
                explanation="Every numerical quantity specifies what it counts or measures ('4 satellites', '10 seconds').",
            ),
            RuleExample(
                requirement="With power applied, the Circuit_Board shall maintain a temperature of less than 30 degrees.",
                passed=False,
                explanation="Omits the measurement scale (Celsius, Fahrenheit, or Kelvin) for '30 degrees'.",
            ),
            RuleExample(
                requirement="The Controller shall trigger the 50 Hz timer within 1.5 minutes of hardware reset.",
                passed=False,
                explanation="Mixes inconsistent time scales within the same statement ('Hz', cycles per second, together with 'minutes' instead of 'seconds').",
            ),
        ),
    ),
    Rule(
        id="R7",
        name="Vague Terms",
        category=RuleCategory.ACCURACY,
        description="Avoid the use of vague terms.",
        notes=(
            "Avoid vague quantifiers ('some', 'any', 'allowable', 'several', 'many', "
            "'a lot of', 'a few', 'almost always', 'nearly', 'about', 'close to', "
            "'approximate'), vague adjectives ('ancillary', 'relevant', 'routine', "
            "'common', 'generic', 'significant', 'flexible', 'expandable', 'typical', "
            "'sufficient', 'adequate', 'appropriate', 'efficient', 'effective', "
            "'proficient', 'reasonable', 'customary'), and vague adverbs ('usually', "
            "'approximately', 'sufficiently', 'typically', and similar '-ly' words)."
            "The listed terms are non-exhaustive examples; flag any other vague/ambiguous phrasing or unquantified temporal dependency."
        ),
        examples=(
            RuleExample(
                requirement="The System shall have an Availability of greater than 99% over a period of 1000 operating hours.",
                passed=True,
                explanation="Replaces vague frequency modifiers with explicit, verifiable figures.",
            ),
            RuleExample(
                requirement="The ATM shall display the Customer Account_Balance in accordance with Display Standard XYZ within 2 seconds.",
                passed=True,
                explanation="Explicitly names the exact data item and constraint with no vague adjectives or adverbs.",
            ),
            RuleExample(
                requirement="The ATM shall display relevant Customer information.",
                passed=False,
                explanation="Uses the vague adjective 'relevant' without specifying which information must be displayed.",
            ),
            RuleExample(
                requirement="The System shall usually be online during Operating_Hours.",
                passed=False,
                explanation="Uses the vague adverb 'usually', which is ambiguous and unverifiable.",
            ),
        ),
    ),
    Rule(
        id="R8",
        name="Escape Clauses",
        category=RuleCategory.ACCURACY,
        description=(
            "Avoid the inclusion of escape clauses that state vague conditions "
            "or possibilities, such as 'so far as is possible', 'as little as "
            "possible', 'where possible', 'as much as possible', 'if it should "
            "prove necessary', 'if necessary', 'to the extent necessary', "
            "'as appropriate', 'as required', 'to the extent practical', and "
            "'if practicable'."
        ),
        notes=(
            "Escape clauses create an excuse not to implement a requirement, "
            "making a binding 'shall' statement appear optional and unverifiable."
        ),
        examples=(
            RuleExample(
                requirement="The GPS shall display the User_Location in accordance with Display Standard XYZ.",
                passed=True,
                explanation="States a clear obligation without any escape clause.",
            ),
            RuleExample(
                requirement="When Battery_Charge drops below 15%, the Telemetry_Unit shall reduce Transmission_Power to 10 mW.",
                passed=True,
                explanation="Uses an explicit, verifiable trigger condition rather than a vague escape clause.",
            ),
            RuleExample(
                requirement="The GPS shall, where there is sufficient space, display the User_Location in accordance with Display Standard XYZ.",
                passed=False,
                explanation="Includes the escape clause 'where there is sufficient space', making compliance subjective.",
            ),
            RuleExample(
                requirement="The Telemetry_Unit shall, as far as practicable, log diagnostic events as appropriate.",
                passed=False,
                explanation="Contains escape clauses ('as far as practicable', 'as appropriate') that weaken the obligation.",
            ),
        ),
    ),
    Rule(
        id="R9",
        name="Open-Ended Clauses",
        category=RuleCategory.ACCURACY,
        description=(
            "Avoid open-ended, non-specific clauses such as 'including but not "
            "limited to', 'etc.' and 'and so on'."
        ),
        notes=(
            "Open-ended clauses imply there is more required without stating "
            "exactly what, leaving scope ambiguous and incomplete."
        ),
        examples=(
            RuleExample(
                requirement="The ATM shall display the Customer Account_Number in accordance with Display Standard XYZ.",
                passed=True,
                explanation="Explicitly specifies the required item without an open-ended list.",
            ),
            RuleExample(
                requirement="The Audit_Logger shall record the Event_Timestamp in UTC format within 100 ms of each Authentication_Event.",
                passed=True,
                explanation="Defines a closed, specific obligation with no open-ended phrasing.",
            ),
            RuleExample(
                requirement="The ATM shall display the Customer Account_Number, Account_Balance, and so on per Display Standard XYZ.",
                passed=False,
                explanation="Uses the open-ended phrase 'and so on', leaving required items unspecified.",
            ),
            RuleExample(
                requirement="The Audit_Logger shall record security events, including but not limited to login failures, password resets, etc.",
                passed=False,
                explanation="Uses 'including but not limited to' and 'etc.', leaving the scope of required events open-ended.",
            ),
        ),
    ),
    Rule(
        id="R10",
        name="Superfluous Infinitives",
        category=RuleCategory.CONCISION,
        description=(
            "Avoid the use of superfluous infinitives such as 'to be designed to', "
            "'to be able to', 'to be capable of', 'to enable', 'to allow'."
        ),
        notes=(
            "Write 'The <entity> shall <action>' directly instead of 'shall be able to "
            "<action>' or 'shall be designed to be capable of <action>'. Superfluous "
            "infinitives make verification ambiguous and often hide missing trigger "
            "conditions."
        ),
        examples=(
            RuleExample(
                requirement="While in Armed_State, the Weapon_System shall store the Location of each Ordnance within 1 second.",
                passed=True,
                explanation="Uses the direct action verb ('shall store') without superfluous infinitives.",
            ),
            RuleExample(
                requirement="When requested by the Operator, the Reporting_Service shall export the Monthly_Report in PDF format within 5 seconds.",
                passed=True,
                explanation="States the required system action directly under an explicit trigger condition.",
            ),
            RuleExample(
                requirement="While in Armed_State, the Weapon_System shall be able to store the location of each Ordnance.",
                passed=False,
                explanation="Contains the superfluous infinitive 'be able to' instead of directly stating the action.",
            ),
            RuleExample(
                requirement="The Reporting_Service shall be designed to be capable of allowing the Operator to export reports.",
                passed=False,
                explanation="Stacks multiple superfluous infinitives ('be designed to', 'be capable of', 'allowing').",
            ),
        ),
    ),
    Rule(
        id="R11",
        name="Separate Clauses",
        category=RuleCategory.CONCISION,
        description="Use a separate clause for each condition or qualification.",
        notes=(
            "Each requirement should have a main clause describing the basic "
            "function, supplemented by distinct, clearly identifiable sub-clauses "
            "for each condition or qualification. Do not insert clauses in a way "
            "that separates the object of the sentence from the main verb."
        ),
        examples=(
            RuleExample(
                requirement="The Navigation_Beacon shall provide to each Maritime_User, Augmentation_Data having the characteristics defined in ICD-01 at an accuracy of less than or equal to 20 meters.",
                passed=True,
                explanation="Keeps the basic action and object intact, followed by separate qualifying sub-clauses.",
            ),
            RuleExample(
                requirement="While in Cruise_Mode, the Autopilot shall maintain Cabin_Pressure at 75 ± 2 kPa.",
                passed=True,
                explanation="Places the condition in a distinct leading clause and keeps the main verb-object clause unbroken.",
            ),
            RuleExample(
                requirement="The Navigation_Beacon shall provide Augmentation_Data having the characteristics defined in ICD-01 at an accuracy of less than or equal to 20 meters to each Maritime_User.",
                passed=False,
                explanation="Inserts qualifying phrases so that the recipient of the action is separated from the verb.",
            ),
            RuleExample(
                requirement="The Autopilot shall, when in Cruise_Mode and all external doors are locked, maintain, within tolerance limits, Cabin_Pressure at 75 ± 2 kPa.",
                passed=False,
                explanation="Embeds interrupting clauses directly between 'shall', the main verb, and its object instead of separating them cleanly.",
            ),
        ),
    ),
    Rule(
        id="R12",
        name="Correct Grammar",
        category=RuleCategory.NON_AMBIGUITY,
        description="Use correct grammar.",
        notes=(
            "Incorrect grammar (wrong verb tense/form, subject-verb disagreement, "
            "or misplaced modifiers such as 'only' or 'each of') clouds intent and "
            "causes misinterpretation."
        ),
        examples=(
            RuleExample(
                requirement="While in Active_State, the Weapon_System shall store the Location of each Ordnance.",
                passed=True,
                explanation="Uses grammatically correct verb form ('shall store') and clear sentence structure.",
            ),
            RuleExample(
                requirement="The Corporate_Website shall display information using Approved_Fonts defined in Display Standard XYZ.",
                passed=True,
                explanation="Avoids misplaced modifiers and expresses the constraint grammatically.",
            ),
            RuleExample(
                requirement="While in Active_State, the Weapon_System shall storing the location of all ordnance.",
                passed=False,
                explanation="Contains a grammatical verb error ('shall storing') that clouds meaning.",
            ),
            RuleExample(
                requirement="The Corporate_Website shall only use Approved_Fonts.",
                passed=False,
                explanation="Misplaces 'only' before 'use', grammatically implying the website performs no function other than using fonts.",
            ),
        ),
    ),
    Rule(
        id="R13",
        name="Correct Spelling",
        category=RuleCategory.NON_AMBIGUITY,
        description="Use correct spelling.",
        notes=(
            "Avoid misspellings and wrong homophones ('ordinance' vs 'ordnance', "
            "'brake' vs 'break', 'red' vs 'read'), as well as inconsistent acronym "
            "capitalization, hyphenation, and compound word forms."
        ),
        examples=(
            RuleExample(
                requirement="While in Active_State, the Weapon_System shall store the Location of each Ordnance.",
                passed=True,
                explanation="Uses the correctly spelled domain term 'Ordnance' (weapons and ammunition).",
            ),
            RuleExample(
                requirement="When the Driver presses the Brake_Pedal, the Braking_Subsystem shall decelerate the Vehicle within 200 ms.",
                passed=True,
                explanation="All technical and common terms are spelled accurately and consistently.",
            ),
            RuleExample(
                requirement="While in Active_State, the Weapon_System shall store the location of each ordinance.",
                passed=False,
                explanation="Uses the wrong homophone 'ordinance' (a law/regulation) instead of 'ordnance'.",
            ),
            RuleExample(
                requirement="When the Driver presses the Break_Pedal, the Braking_Subsytem shall decelarate the Vehicle within 200 ms.",
                passed=False,
                explanation="Contains multiple spelling and homophone errors ('Break_Pedal', 'Subsytem', 'decelarate').",
            ),
        ),
    ),
    Rule(
        id="R14",
        name="Correct Punctuation",
        category=RuleCategory.NON_AMBIGUITY,
        description="Use correct punctuation.",
        notes=(
            "Incorrect or excessive punctuation—especially misplaced commas—can "
            "confuse which clause a modifier or constraint applies to."
        ),
        examples=(
            RuleExample(
                requirement="The Navigation_Beacon shall provide to each Maritime_User engaged in Harbor_Approach_Maneuvering, Navigation_Data defined in ICD-01 at an accuracy of less than 20 meters.",
                passed=True,
                explanation="Correct comma placement makes clear that the 20-meter accuracy applies to the Navigation_Data.",
            ),
            RuleExample(
                requirement="When Over_Pressure is detected, the Safety_Valve shall open within 500 ms.",
                passed=True,
                explanation="Uses clean, unambiguous punctuation to separate the leading condition from the main clause.",
            ),
            RuleExample(
                requirement="The Navigation_Beacon shall provide Navigation_Data defined in ICD-01 to each Maritime_User, engaged in Harbor_Approach_Maneuvering at an accuracy of less than 20 meters.",
                passed=False,
                explanation="Misplaced comma makes it appear that the 20-meter accuracy applies to the maneuver rather than the data.",
            ),
            RuleExample(
                requirement="When Over_Pressure is detected the Safety_Valve, shall open, within 500 ms",
                passed=False,
                explanation="Contains misplaced commas splitting subject from verb and omits ending punctuation.",
            ),
        ),
    ),
    Rule(
        id="R15",
        name="Logical Expressions",
        category=RuleCategory.NON_AMBIGUITY,
        description=(
            "Use a defined convention to express logical expressions such as "
            "'[X AND Y]', '[X OR Y]', '[X XOR Y]', 'NOT [X OR Y]'."
        ),
        notes=(
            "Capitalize or italicize logical conjunctions (AND, OR, XOR, NOT) and "
            "use square brackets to control conditional scope. Avoid ambiguous "
            "'and/or'—use explicit inclusive OR ('at least one of') or exclusive OR "
            "('EITHER X OR Y but NOT both')."
        ),
        examples=(
            RuleExample(
                requirement="When [the Cruise_Control is Engaged] AND [the Accelerator is Applied], the Engine_Management_System shall disengage the Speed_Control_Subsystem within 200 ms.",
                passed=True,
                explanation="Uses explicit capitalized logical operator AND with square brackets delimiting each condition.",
            ),
            RuleExample(
                requirement="When EITHER [the Clutch is Disengaged] OR [the Brake is Applied], the Engine_Management_System shall disengage the Speed_Control_Subsystem within 200 ms.",
                passed=True,
                explanation="Expresses the logical disjunction explicitly using standardized notation.",
            ),
            RuleExample(
                requirement="The Engine_Management_System shall disengage the Speed_Control_Subsystem within 200 ms when the Cruise_Control is engaged, and the Driver applies the Accelerator.",
                passed=False,
                explanation="Uses unformatted lowercase 'and' without brackets, blurring logical condition grouping.",
            ),
            RuleExample(
                requirement="When the Clutch is Disengaged and/or the Brake is Applied, the Engine_Management_System shall disengage the Speed_Control_Subsystem within 200 ms.",
                passed=False,
                explanation="Uses ambiguous 'and/or' instead of an explicit logical expression convention.",
            ),
        ),
    ),
    Rule(
        id="R16",
        name='Use of "Not"',
        category=RuleCategory.NON_AMBIGUITY,
        description='Avoid the use of the word "not".',
        notes=(
            "Negative requirements ('shall not fail', 'shall not contain mercury') "
            "imply 'not ever' and cannot be verified in finite time or precision. "
            "Rewrite positively to state what the entity shall do. Exceptions: "
            "explicit logical 'NOT' in conditions (R15) or unambiguously verifiable constraints."
        ),
        examples=(
            RuleExample(
                requirement="The System shall have an Availability of greater than or equal to 95% during Operating_Hours.",
                passed=True,
                explanation="States a positive, measurable availability target instead of a negative prohibition.",
            ),
            RuleExample(
                requirement="The System shall limit metallic mercury exposure to less than or equal to 0.025 mg/m3 over a period of 8 hours.",
                passed=True,
                explanation="Expresses the safety requirement positively with a verifiable quantitative limit.",
            ),
            RuleExample(
                requirement="The System shall not fail.",
                passed=False,
                explanation="Uses 'not' to express an obligation requiring infinite time to verify.",
            ),
            RuleExample(
                requirement="The System shall not contain mercury.",
                passed=False,
                explanation="Uses 'not' in a way that demands infinite measurement accuracy and precision to verify.",
            ),
        ),
    ),
    Rule(
        id="R17",
        name="Use of Oblique Symbol",
        category=RuleCategory.NON_AMBIGUITY,
        description='Avoid the use of the oblique ("/") symbol.',
        notes=(
            "The slash ('/') has too many possible meanings (e.g. 'Open/Close', "
            "'user/operator', 'and/or'). Exceptions: units of measure ('km/h'), "
            "symmetrical value tolerances ('+/- 5 degrees F'), and ratios/fractions ('1/16')."
        ),
        examples=(
            RuleExample(
                requirement="When an Open_Command is received, the User_Management_System shall open the User_Account in less than 1 second.",
                passed=True,
                explanation="States the single intended action explicitly without an ambiguous slash.",
            ),
            RuleExample(
                requirement="While in Cruise_Mode, the Vehicle shall maintain speed within ±2 km/h of the Target_Speed.",
                passed=True,
                explanation="Uses '/' only within a standard unit of measure ('km/h'), which is explicitly permitted.",
            ),
            RuleExample(
                requirement="The User_Management_System shall Open/Close the User_Account in less than 1 second.",
                passed=False,
                explanation="Uses the oblique symbol ('Open/Close'), leaving unclear whether open, close, or both are required.",
            ),
            RuleExample(
                requirement="The System shall notify the user/operator when a network/power fault occurs.",
                passed=False,
                explanation="Uses slashes ('user/operator', 'network/power') that create ambiguity over scope and combinations.",
            ),
        ),
    ),
    Rule(
        id="R18",
        name="Single Thought Sentence",
        category=RuleCategory.SINGULARITY,
        description=(
            "Write a single sentence that contains a single thought conditioned "
            "and qualified by relevant sub-clauses."
        ),
        notes=(
            "Avoid multiple sentences in one requirement, compound sentences with "
            "multiple subject/verb/object sequences, or multiple distinct actions "
            "listed under one condition. Do not treat an appended glossary block "
            "after '---' as part of the requirement sentence."
        ),
        examples=(
            RuleExample(
                requirement="While in Active_State, the Record_Subsystem shall display per Display Standard XYZ the Name of each Line_Item, without obscuring the User_ID.",
                passed=True,
                explanation="Expresses a single requirement action in one declarative sentence.",
            ),
            RuleExample(
                requirement="If the Water_Temperature in the Boiler increases to greater than 85 degrees Celsius, the Control_Subsystem shall close the Inlet_Valve in less than 1 second.",
                passed=True,
                explanation="Contains one condition and one single action in a single sentence.",
            ),
            RuleExample(
                requirement="While in Active_State, the Record_Subsystem shall display the Name of each Line_Item and shall record the Location of each Line_Item, without obscuring the User_ID.",
                passed=False,
                explanation="Combines two separate requirement actions ('display' and 'record') into one statement.",
            ),
            RuleExample(
                requirement="The Website shall use only approved fonts. The approved fonts are Font1, Font2, and Font3.",
                passed=False,
                explanation="Spans two sentences instead of expressing a single self-contained thought referencing a glossary term.",
            ),
        ),
    ),
    Rule(
        id="R19",
        name="Combinators",
        category=RuleCategory.SINGULARITY,
        description=(
            "Avoid words that join or combine clauses, such as 'and', 'or', "
            "'then', 'unless', 'but', 'as well as', 'but also', 'however', "
            "'whether', 'meanwhile', 'whereas', 'on the other hand', or 'otherwise'."
        ),
        notes=(
            "Combinators typically join multiple thoughts in violation of R18; split "
            "into separate requirements or use explicit logical expressions (R15) "
            "for conditions. Exception: approved glossary terms such as 'Command_and_Control'."
        ),
        examples=(
            RuleExample(
                requirement="The System shall display the Location of the Lead_Vehicle per Display Standard XYZ.",
                passed=True,
                explanation="Expresses a single verifiable action with no clause-combining words.",
            ),
            RuleExample(
                requirement="The Security_System shall categorize each User as EITHER Trusted OR Not_Trusted.",
                passed=True,
                explanation="Uses an explicit logical expression (R15) for a single categorization action rather than an ambiguous combinator.",
            ),
            RuleExample(
                requirement="The System shall display the Location and Identity of the Lead_Vehicle.",
                passed=False,
                explanation="Uses 'and' to combine two separately verifiable outputs into one requirement.",
            ),
            RuleExample(
                requirement="The System shall provide an audible or visual alarm unless the Operator mutes the console, otherwise it shall log a warning.",
                passed=False,
                explanation="Chains multiple combinators ('or', 'unless', 'otherwise'), bundling multiple thoughts and ambiguous choices.",
            ),
        ),
    ),
    Rule(
        id="R20",
        name="Purpose Phrases",
        category=RuleCategory.SINGULARITY,
        description=(
            "Avoid phrases that indicate the 'purpose of', 'intent of', or "
            "'reason for' the need statement or requirement statement."
        ),
        notes=(
            "Remove purpose/rationale phrases such as 'in order to', 'so that', "
            "'thus allowing', or explanatory sentences from the requirement text "
            "and place that context in the separate Rationale attribute (A1)."
        ),
        examples=(
            RuleExample(
                requirement="The Record_Subsystem shall display the Name of each Line_Item per Display Standard XYZ.",
                passed=True,
                explanation="States the requirement concisely without embedding rationale in the statement.",
            ),
            RuleExample(
                requirement="When an off-nominal condition occurs, the Operation_Logger shall record the Warning_Message within 100 ms.",
                passed=True,
                explanation="Focuses solely on the required action without superfluous purpose or origin phrases.",
            ),
            RuleExample(
                requirement="The Record_Subsystem shall display the Name of each Line_Item so that the Operator can confirm that it is the correct Item.",
                passed=False,
                explanation="Includes rationale ('so that the Operator can confirm...') inside the requirement statement.",
            ),
            RuleExample(
                requirement="The Backup_Service shall encrypt stored archives in order to protect customer privacy and thus allowing compliance with audit rules.",
                passed=False,
                explanation="Embeds purpose phrases ('in order to', 'thus allowing') that belong in the Rationale attribute.",
            ),
        ),
    ),
    Rule(
        id="R21",
        name="Parentheses",
        category=RuleCategory.SINGULARITY,
        description="Avoid parentheses and brackets containing subordinate text.",
        notes=(
            "Parenthetical clauses usually contain superfluous information or "
            "rationale that belongs in the Rationale attribute (A1), or introduce "
            "ambiguity. Exception: square brackets '[...]' used by agreed convention "
            "for logical expressions (R15)."
        ),
        examples=(
            RuleExample(
                requirement="If the Water_Temperature increases to greater than 85 degrees Celsius, the Control_Unit shall disconnect power from the Boiler within 500 ms.",
                passed=True,
                explanation="States the condition cleanly with no parenthetical subordinate commentary.",
            ),
            RuleExample(
                requirement="When [the Door is Open] AND [the Motor is Running], the Safety_Controller shall stop the Motor within 100 ms.",
                passed=True,
                explanation="Uses square brackets strictly for logical expressions per R15, with no parenthetical side notes.",
            ),
            RuleExample(
                requirement="When the Water_Temperature exceeds 85 degrees Celsius (usually towards the end of the boiling cycle), the Control_Unit shall disconnect power from the Boiler within 500 ms.",
                passed=False,
                explanation="Contains subordinate parenthetical commentary inside the requirement text.",
            ),
            RuleExample(
                requirement="The Authentication_Service shall expire each User_Session (including idle web and mobile sessions) after 30 minutes.",
                passed=False,
                explanation="Uses parentheses to tuck scope clarifications into the statement instead of stating them explicitly.",
            ),
        ),
    ),
    Rule(
        id="R22",
        name="Enumeration",
        category=RuleCategory.SINGULARITY,
        description=(
            "Enumerate sets explicitly instead of using a group noun to name the set."
        ),
        notes=(
            "Avoid ambiguous group nouns or umbrella verbs implying multiple "
            "unspecified functions or entities (e.g. 'manage temperature-related "
            "functions', 'monitor system temperature'). Exception: a group term "
            "is acceptable when its members are explicitly defined in an "
            "accompanying glossary or data dictionary."
        ),
        examples=(
            RuleExample(
                requirement="The Thermal_Control_System shall maintain the System_Temperature between 95 degrees Celsius and 98 degrees Celsius.",
                passed=True,
                explanation="States a single explicit function rather than an unspecified group of functions.",
            ),
            RuleExample(
                requirement=(
                    "The Portal shall display Account_Information within 2 seconds.\n\n"
                    "---\n\n"
                    "Where the following terms are defined as follows:\n"
                    "* Account_Information: _Account_Name, Account_Number, and Account_Balance._"
                ),
                passed=True,
                explanation="Uses a group term whose members are explicitly enumerated in the accompanying glossary.",
            ),
            RuleExample(
                requirement="The thermal control system shall manage temperature-related functions.",
                passed=False,
                explanation="Uses the group noun 'temperature-related functions' without enumerating each function.",
            ),
            RuleExample(
                requirement="The thermal control system shall monitor system temperature.",
                passed=False,
                explanation="Uses the umbrella verb 'monitor', leaving unspecified whether it must display, maintain, or log the temperature.",
            ),
        ),
    ),
    Rule(
        id="R23",
        name="Supporting Diagram, Model, or ICD",
        category=RuleCategory.SINGULARITY,
        description=(
            "When a need or requirement is related to complex behavior, refer to "
            "a supporting diagram, model, or ICD."
        ),
        notes=(
            "For complex multi-parameter behavior (e.g. coupled timing sequences, "
            "turn-on voltage waveforms with rise time/overshoot/dampening) or "
            "system interfaces, refer to a supporting drawing, model, or Interface "
            "Control Document (ICD) using consistent terminology (R36)."
        ),
        examples=(
            RuleExample(
                requirement="[Within 5 seconds of the temperature exceeding 95 degrees Celsius] AND [within 2 seconds of each other as shown in Timing_Diagram_6], the Control_System shall close [Valve A AND Valve B].",
                passed=True,
                explanation="References 'Timing_Diagram_6' to clarify complex coupled timing constraints.",
            ),
            RuleExample(
                requirement="Power_Supply_1 shall provide electrical power to Avionics_Unit_2 having the characteristics defined in ICD-012, Table 123.",
                passed=True,
                explanation="References an explicit Interface Control Document (ICD) for multi-parameter interface behavior.",
            ),
            RuleExample(
                requirement="The Control_System shall close Valves A AND B within 5 seconds of the temperature exceeding 95 degrees Celsius AND within 2 seconds of each other.",
                passed=False,
                explanation="Leaves complex coupled timing relationships in prose alone without referencing a supporting timing diagram.",
            ),
            RuleExample(
                requirement="Upon turn-on, the Power_Unit shall ramp voltage to 28 V with a 5 ms rise time, under 4% overshoot, 12 ms dampening time, and ripple below 50 mV across all load steps.",
                passed=False,
                explanation="Crams a complex multi-parameter turn-on waveform into prose instead of referencing a supporting drawing or ICD.",
            ),
        ),
    ),
    Rule(
        id="R24",
        name="Pronouns",
        category=RuleCategory.COMPLETENESS,
        description="Avoid the use of personal and indefinite pronouns.",
       notes=(
            "Repeat proper nouns in full instead of using personal pronouns "
            "('it', 'this', 'that', 'he', 'she', 'they', 'them', 'his') or "
            "indefinite pronouns ('all', 'another', 'any', 'anybody', 'anything', "
            "'both', 'either', 'every', 'few', 'many', 'most', 'much', 'neither', "
            "'none', 'several', 'some', 'someone', 'something', 'such'). "
            "Exception: 'each' used as a determiner before an explicit noun "
            "(e.g. 'each Line_Item') is permitted and preferred per R32."
        ),
        examples=(
            RuleExample(
                requirement="At least 8 hours prior to the Driver_Shift, the Controller shall send the Driver_Itinerary for the day to the Driver.",
                passed=True,
                explanation="Repeats explicit nouns ('Driver_Shift', 'Driver_Itinerary', 'Driver') without pronouns.",
            ),
            RuleExample(
                requirement="When the Sensor detects a Fault_Event, the Sensor shall transmit the Fault_Event packet to the Logger within 50 ms.",
                passed=True,
                explanation="Repeats the noun 'Sensor' and 'Fault_Event' instead of substituting 'it'.",
            ),
            RuleExample(
                requirement="The controller shall send the driver his itinerary for the day. It shall be delivered at least 8 hours prior to his Shift.",
                passed=False,
                explanation="Uses personal pronouns ('his', 'It') that create cross-reference ambiguity.",
            ),
            RuleExample(
                requirement="When the Sensor detects something abnormal, it shall send that to them immediately.",
                passed=False,
                explanation="Relies on indefinite and personal pronouns ('something', 'it', 'that', 'them') instead of explicit nouns.",
            ),
        ),
    ),
    Rule(
        id="R25",
        name="Headings",
        category=RuleCategory.COMPLETENESS,
        description=(
            "Avoid relying on headings to support explanation or understanding "
            "of the need or requirement."
        ),
        notes=(
            "Each requirement must be complete and understandable on its own "
            "without needing the surrounding document section heading, because "
            "requirements managed in a database/RMT are viewed independently."
        ),
        examples=(
            RuleExample(
                requirement="When a Fire_Alarm_Trigger occurs, the System shall sound an Alert defined in Alert Standard XYZ for greater than 20 minutes.",
                passed=True,
                explanation="Completely self-contained; requires no section heading to understand the subject or object.",
            ),
            RuleExample(
                requirement="While in Standby_Mode, the Braking_Subsystem shall consume less than or equal to 15 W.",
                passed=True,
                explanation="Explicitly names the entity ('Braking_Subsystem') and mode rather than assuming them from a heading.",
            ),
            RuleExample(
                requirement="The System shall sound it for greater than 20 minutes.",
                passed=False,
                explanation="Cannot be understood without reading a parent heading (e.g. '4.0 Alert Buzzer Requirements') to know what 'it' refers to.",
            ),
            RuleExample(
                requirement="The subsystem described in this section shall consume less than or equal to 15 W.",
                passed=False,
                explanation="Depends on the document section heading to identify which subsystem the requirement applies to.",
            ),
        ),
    ),
    Rule(
        id="R26",
        name="Absolutes",
        category=RuleCategory.REALISM,
        description="Avoid using unachievable absolutes.",
        notes=(
            "Avoid unachievable or infinitely verifiable absolutes such as "
            "'100% availability', 'all', 'every', 'always', and 'never'. "
            "Treat 'all' and 'every' as violations whenever they refer to a set "
            "that is not explicitly enumerated and closed within the requirement "
            "itself (e.g. 'all other activities', 'all operating conditions'), "
            "even if the set might be finite in the surrounding system context."
        ),
        examples=(
            RuleExample(
                requirement="The System shall have an Availability of greater than or equal to 98% during Operating_Hours.",
                passed=True,
                explanation="Specifies a realistic, bounded, and verifiable availability target.",
            ),
            RuleExample(
                requirement="The System shall have a Mean Time to Failure of greater than or equal to 1000 Operating_Hours.",
                passed=True,
                explanation="Expresses reliability as a verifiable numerical bound rather than an absolute guarantee.",
            ),
            RuleExample(
                requirement="The System shall have 100% availability.",
                passed=False,
                explanation="Uses the unachievable and unverifiable absolute '100%'.",
            ),
            RuleExample(
                requirement="The System shall never fail under all operating conditions.",
                passed=False,
                explanation="Uses unachievable absolutes ('never', 'all') that would require infinite testing to verify.",
            ),
        ),
    ),
    Rule(
        id="R27",
        name="Explicit Conditions",
        category=RuleCategory.CONDITIONS,
        description=(
            "State conditions' applicability explicitly instead of leaving "
            "applicability to be inferred from context."
        ),
        notes=(
            "When a requirement is not ubiquitous, explicitly state the triggering "
            "event, operational state/mode, or environmental condition under which "
            "it applies."
        ),
        examples=(
            RuleExample(
                requirement="In the event of Fire_Detection, the Fire_Control_Subsystem shall set the Free_Access_Mode to ON within 500 ms.",
                passed=True,
                explanation="Explicitly states the triggering condition ('In the event of Fire_Detection').",
            ),
            RuleExample(
                requirement="While in Power_Saving_Mode, the Sensor_Node shall consume less than or equal to 5 mW.",
                passed=True,
                explanation="Explicitly identifies the operational mode under which the power constraint applies.",
            ),
            RuleExample(
                requirement="The Fire_Control_Subsystem shall set the Free_Access_Mode to ON within 500 ms.",
                passed=False,
                explanation="Omits the triggering event or condition under which Free_Access_Mode must be enabled.",
            ),
            RuleExample(
                requirement="The Alarm_Controller shall sound the evacuation siren for 120 seconds.",
                passed=False,
                explanation="Leaves the triggering condition for sounding the siren unstated and implicit.",
            ),
        ),
    ),
    Rule(
        id="R28",
        name="Multiple Conditions",
        category=RuleCategory.CONDITIONS,
        description=(
            "Express the propositional nature of a condition explicitly for a "
            "single action instead of giving lists of actions for a specific "
            "condition."
        ),
        notes=(
            "When multiple conditions govern a single action, make explicit whether "
            "all conditions must hold simultaneously (conjunction: AND) or any one "
            "suffices (disjunction: OR, or split into separate atomic requirements)."
        ),
        examples=(
            RuleExample(
                requirement="The Audit_System shall change the Action_Item status requested by the Audit_Clerk when [the Audit_Clerk originated the Action_Item] AND [the Audit_Clerk is the Actionee] AND [the Audit_Clerk is the Reviewer].",
                passed=True,
                explanation="Explicitly specifies that all three conditions must hold as a logical conjunction (AND).",
            ),
            RuleExample(
                requirement="The Audit_System shall change the Action_Item status requested by the Audit_Clerk when the Audit_Clerk originated the Action_Item.",
                passed=True,
                explanation="Separates a disjunctive condition into its own atomic, unambiguously verifiable requirement.",
            ),
            RuleExample(
                requirement="The Audit_Clerk shall be able to change the status of the action item when: the Audit_Clerk originated the item; the Audit_Clerk is the actionee; and the Audit_Clerk is the reviewer.",
                passed=False,
                explanation="Leaves unclear whether all listed conditions must hold together (AND) or any one of them (OR).",
            ),
            RuleExample(
                requirement="In the event of Fire_Detection, the Fire_Control_Subsystem shall set Free_Access_Mode to ON, unlock Fire_Doors, and sound the Evacuation_Alarm.",
                passed=False,
                explanation="Gives a list of multiple actions under one condition instead of separate single-action requirements.",
            ),
        ),
    ),
    Rule(
        id="R29",
        name="Classification",
        category=RuleCategory.UNIQUENESS,
        description=(
            "Classify needs and requirements according to the aspects of the "
            "problem or system it addresses."
        ),
        notes=(
            "Set/management-level rule: assign a type/category attribute (e.g. "
            "Functional, Performance, Operational, Reliability, Availability, "
            "Maintainability, Safety, Security, Compliance, Physical) defined in "
            "the project schema to aid duplicate, conflict, and completeness checks."
        ),
        examples=(
            RuleExample(
                requirement="[Type: Security] After 5 consecutive failed logins, the Authentication_Service shall lock the User_Account for 15 minutes.",
                passed=True,
                explanation="Explicitly classifies the requirement under a defined system aspect ('Security').",
            ),
            RuleExample(
                requirement="[Category: Performance] When a search query is submitted, the Catalog_Service shall return results within 500 ms.",
                passed=True,
                explanation="Assigns a clear classification attribute ('Performance') matching the project taxonomy.",
            ),
            RuleExample(
                requirement="Unclassified requirement set mixing functional, safety, security, and physical constraints with no type or category attributes.",
                passed=False,
                explanation="Fails to classify requirements by type/category, impeding conflict and omission analysis.",
            ),
            RuleExample(
                requirement="[Category: Misc] The Braking_Subsystem shall stop the Vehicle within 35 meters from 100 km/h on dry asphalt.",
                passed=False,
                explanation="Uses an uninformative catch-all label ('Misc') instead of classifying by the system aspect addressed (e.g. Safety/Performance).",
            ),
        ),
    ),
    Rule(
        id="R30",
        name="Unique Expression",
        category=RuleCategory.UNIQUENESS,
        description="Express each need and requirement once and only once.",
        notes=(
            "Set-level rule: avoid exact duplicates as well as overlapping or "
            "semantically equivalent requirements worded slightly differently "
            "within the same requirement set."
        ),
        examples=(
            RuleExample(
                requirement="The System shall generate a Financial_Report containing the information defined in Deliverable Standard XYZ within 10 seconds.",
                passed=True,
                explanation="Expresses the obligation once and uniquely without overlapping restatements.",
            ),
            RuleExample(
                requirement="REQ-1: The System shall encrypt Stored_Passwords using AES-256. REQ-2: The System shall log each Login_Attempt with a UTC Timestamp.",
                passed=True,
                explanation="Each requirement in the set addresses a distinct, non-overlapping obligation.",
            ),
            RuleExample(
                requirement="REQ-1: The System shall generate a report of financial transactions per Standard XYZ. REQ-2: The System shall generate a financial report per Standard XYZ.",
                passed=False,
                explanation="Contains overlapping requirements where the first is a subset of the second.",
            ),
            RuleExample(
                requirement="REQ-1: The Aircraft shall limit Cruise_Airspeed to 250 knots. REQ-2: The Aircraft shall not exceed 250 knots while cruising.",
                passed=False,
                explanation="States the exact same constraint twice using slightly different wording.",
            ),
        ),
    ),
    Rule(
        id="R31",
        name="Solution Free",
        category=RuleCategory.ABSTRACTION,
        description=(
            "Avoid stating implementation in a requirement statement unless "
            "there is rationale for constraining the design."
        ),
        notes=(
            "Design input requirements should specify 'what' the entity must do "
            "rather than 'how' it is implemented (specific hardware components, "
            "algorithms, or design mechanisms), unless explicitly justified as a "
            "design constraint."
        ),
        examples=(
            RuleExample(
                requirement="When the presence of a Pedestrian that needs to cross the street at the Intersection during Day_Light_Hours is detected, the Traffic_Control_System shall issue a Traffic_Stop_Signal for Average_Pedestrian_Crossing_Time.",
                passed=True,
                explanation="Specifies the required system behavior without prescribing a specific implementation.",
            ),
            RuleExample(
                requirement="The Diagnostic_System shall measure Blood_Glucose_Concentration with an accuracy of ±5 mg/dL.",
                passed=True,
                explanation="States the required measurement capability without mandating specific hardware or optical components.",
            ),
            RuleExample(
                requirement="When a pedestrian signals their presence by pressing a button on the traffic-light pillar, the traffic light shall turn red for the traffic to stop.",
                passed=False,
                explanation="Prescribes solution-biased design details ('button on the traffic-light pillar', 'traffic light').",
            ),
            RuleExample(
                requirement="The Diagnostic_System shall use a 650 nm laser diode and an optical prism to measure Blood_Glucose_Concentration.",
                passed=False,
                explanation="Dictates specific hardware implementation ('650 nm laser diode', 'optical prism') instead of the needed capability.",
            ),
        ),
    ),
    Rule(
        id="R32",
        name="Universal Qualification",
        category=RuleCategory.QUANTIFIERS,
        description=(
            "Use 'each' instead of 'all', 'any', or 'both' when universal "
            "quantification is intended."
        ),
        notes=(
            "Using 'all', 'any', or 'both' blurs whether the action applies to the "
            "entire set collectively or to each individual element, and 'all' can "
            "be unverifiable unless the set is explicitly closed."
        ),
        examples=(
            RuleExample(
                requirement="When an off-nominal condition occurs, the Operation_Logger shall record each Warning_Message within 100 ms.",
                passed=True,
                explanation="Uses 'each' to specify unambiguous universal quantification over every individual message.",
            ),
            RuleExample(
                requirement="The Record_Subsystem shall display per Display Standard XYZ the Name of each Line_Item.",
                passed=True,
                explanation="Uses 'each' instead of 'all' when referring to individual Line_Items.",
            ),
            RuleExample(
                requirement="When an off-nominal condition occurs, the Operation_Logger shall record any (or all) warning messages.",
                passed=False,
                explanation="Uses ambiguous universal quantifiers ('any', 'all') instead of 'each'.",
            ),
            RuleExample(
                requirement="The Record_Subsystem shall display per Display Standard XYZ the Names of all of the Line_Items.",
                passed=False,
                explanation="Uses 'all' instead of 'each', making individual element verification less clear.",
            ),
        ),
    ),
    Rule(
        id="R33",
        name="Range of Values",
        category=RuleCategory.TOLERANCE,
        description=(
            "Define each quantity with a range of values appropriate to the "
            "entity to which the quantity applies and against which the entity "
            "will be verified or validated."
        ),
        notes=(
            "Single-point performance values (e.g. 'at 100 liters per second') or "
            "vague approximations ('approximately 1 meter') are difficult to verify; "
            "express quantities with tolerances, upper/lower limits, or explicit "
            "ranges (e.g. '100 ± 10 liters per second', 'less than 10 parts per billion')."
        ),
        examples=(
            RuleExample(
                requirement="While in operation, the Pumping_Station shall maintain Water_Flow at 100 ± 10 liters per second.",
                passed=True,
                explanation="Defines the target quantity with an explicit, verifiable tolerance range.",
            ),
            RuleExample(
                requirement="The Flight_Information_System shall display Current_Altitude per Display Standard XYZ with an accuracy of ±1 meter.",
                passed=True,
                explanation="Expresses the measurement accuracy as a clear tolerance band ('±1 meter').",
            ),
            RuleExample(
                requirement="While in operation, the Pumping_Station shall maintain the flow of water at 100 liters per second.",
                passed=False,
                explanation="Specifies an exact single-point value ('100') without an acceptable range or tolerance.",
            ),
            RuleExample(
                requirement="The Flight_Information_System shall display the current altitude to approximately 1 meter resolution.",
                passed=False,
                explanation="Uses the vague approximation 'approximately 1 meter' instead of a defined tolerance range.",
            ),
        ),
    ),
    Rule(
        id="R34",
        name="Measurable Performance",
        category=RuleCategory.QUANTIFICATION,
        description=(
            "Provide specific measurable performance targets appropriate to the "
            "entity to which the requirement is stated and against which the "
            "entity will be verified to meet."
        ),
        notes=(
            "Avoid unmeasured qualitative terms such as 'prompt', 'fast', "
            "'routine', 'maximum', 'minimum', 'optimum', 'nominal', 'easy to use', "
            "'close quickly', 'high speed', 'medium-sized', 'best practices', "
            "and 'user-friendly'; replace them with measurable quantities."
        ),
        examples=(
            RuleExample(
                requirement="While in operation, the System shall consume less than or equal to 50 W of Main_Power.",
                passed=True,
                explanation="Provides a concrete, verifiable quantitative performance target.",
            ),
            RuleExample(
                requirement="When a query is submitted, the Search_Service shall return matching records within 500 ms.",
                passed=True,
                explanation="Defines a specific, measurable latency target ('within 500 ms').",
            ),
            RuleExample(
                requirement="While in operation, the System shall use minimum power.",
                passed=False,
                explanation="Uses the unmeasurable performance term 'minimum' instead of a quantifiable target.",
            ),
            RuleExample(
                requirement="The System shall conform to best practices and provide a user-friendly, fast response.",
                passed=False,
                explanation="Relies on qualitative, unmeasurable terms ('best practices', 'user-friendly', 'fast').",
            ),
        ),
    ),
    Rule(
        id="R35",
        name="Temporal Dependencies",
        category=RuleCategory.QUANTIFICATION,
        description=(
            "Define temporal dependencies explicitly instead of using indefinite "
            "temporal keywords such as 'eventually', 'until', 'before', 'after', "
            "'as', 'once', 'earliest', 'latest', 'instantaneous', 'simultaneous', "
            "and 'at last'."
        ),
        notes=(
            "Replace indefinite temporal keywords with explicit, measurable "
            "timing constraints. The listed terms are non-exhaustive examples;"
            "flag any other vague/ambiguous phrasing or unquantified temporal dependency."
        ),
        examples=(
            RuleExample(
                requirement="When activated, the Pump shall remove greater than 99% of the Fluid from the Tank in less than 3 hours of continuous operation.",
                passed=True,
                explanation="Defines an explicit, measurable timing constraint ('in less than 3 hours').",
            ),
            RuleExample(
                requirement="Within 500 ms of receiving a Shutdown_Command, the Controller shall store System_State to Non_Volatile_Memory.",
                passed=True,
                explanation="Replaces vague ordering with an explicit, verifiable time bound ('Within 500 ms').",
            ),
            RuleExample(
                requirement="When activated, continual operation of the pump shall eventually result in the tank being empty.",
                passed=False,
                explanation="Uses the indefinite temporal keyword 'eventually' without a measurable time bound.",
            ),
            RuleExample(
                requirement="The Controller shall save System_State instantaneously after receiving a Shutdown_Command.",
                passed=False,
                explanation="Uses indefinite temporal keywords ('instantaneously', 'after') instead of an explicit time constraint.",
            ),
        ),
    ),
    Rule(
        id="R36",
        name="Consistent Terms and Units",
        category=RuleCategory.UNIFORMITY,
        description=(
            "Ensure each term and unit of measure used throughout need and "
            "requirement sets as well as associated models and other SE artefacts "
            "developed across the lifecycle are consistent with the project's "
            "defined ontology."
        ),
        notes=(
            "Set-level rule: synonyms are not acceptable (e.g. 'Input_Valve' vs "
            "'Inlet_Valve', or 'Radio' / 'Receiver' / 'Terminal' for the same entity). "
            "Keep units of measure and date/time formats consistent across all artifacts."
        ),
        examples=(
            RuleExample(
                requirement="When the Inlet_Valve is connected to the Water_Source, the Control_Subsystem shall open the Inlet_Valve within 1 second.",
                passed=True,
                explanation="Uses the single ontology-defined term 'Inlet_Valve' consistently throughout the statement.",
            ),
            RuleExample(
                requirement="REQ-1: The Sensor shall operate at distances up to 50 m. REQ-2: The Sensor shall maintain ±0.5 m accuracy.",
                passed=True,
                explanation="Uses consistent entity naming and a uniform metric unit ('m') across statements.",
            ),
            RuleExample(
                requirement="When the Input_Valve is connected to the Water_Source, the Control_Subsystem shall open the Inlet_Valve.",
                passed=False,
                explanation="Uses two different terms ('Input_Valve' and 'Inlet_Valve') to refer to the same physical valve.",
            ),
            RuleExample(
                requirement="REQ-1: The Radio shall detect signals at 100 feet. REQ-2: The Receiver shall maintain sensitivity at 30 meters.",
                passed=False,
                explanation="Mixes synonyms ('Radio' vs 'Receiver') and different measurement systems ('feet' vs 'meters').",
            ),
        ),
    ),
    Rule(
        id="R37",
        name="Acronyms",
        category=RuleCategory.UNIFORMITY,
        description=(
            "If acronyms are used, they must be consistent throughout need and "
            "requirement sets as well as associated models and other SE artefacts "
            "developed across the lifecycle."
        ),
        notes=(
            "Set-level rule: define all acronyms in the project glossary and use "
            "one exact acronym form, capitalization, and punctuation everywhere "
            "(e.g. always 'CMDP', never mixing 'CP', 'C.M.D.P.', or 'CmdP', and "
            "never mixing 'Global Positioning System' with 'GPS')."
        ),
        examples=(
            RuleExample(
                requirement="The GPS shall transmit User_Location to the CMDP every 1 second.",
                passed=True,
                explanation="Uses standardized, consistently formatted acronyms ('GPS', 'CMDP').",
            ),
            RuleExample(
                requirement="REQ-1: The GPS shall acquire satellite lock within 30 s. REQ-2: The GPS shall update User_Location every 1 s.",
                passed=True,
                explanation="Uses the same acronym ('GPS') consistently across the requirement set.",
            ),
            RuleExample(
                requirement="REQ-1: The System shall send alerts to the CP. REQ-2: The System shall log responses from C.M.D.P.",
                passed=False,
                explanation="Uses inconsistent acronyms and punctuation ('CP' vs 'C.M.D.P.') for the same Command Post entity.",
            ),
            RuleExample(
                requirement="REQ-1: The Global Positioning System shall report altitude. REQ-2: The GPS shall report heading.",
                passed=False,
                explanation="Mixes the full expanded term ('Global Positioning System') with the acronym ('GPS') across requirements.",
            ),
        ),
    ),
    Rule(
        id="R38",
        name="Abbreviations",
        category=RuleCategory.UNIFORMITY,
        description=(
            "Avoid the use of abbreviations in needs and requirement statements "
            "as well as associated models and other SE lifecycle artefacts."
        ),
        notes=(
            "Abbreviations often have multiple context-dependent meanings (e.g. 'op' "
            "for 'operation' vs 'operator'). Spell out words in full unless a "
            "single-meaning abbreviation is explicitly defined in the project glossary."
        ),
        examples=(
            RuleExample(
                requirement="During nominal operation, the System shall alert the Operator within 2 seconds of a Fault_Event.",
                passed=True,
                explanation="Spells out 'operation', 'Operator', and 'seconds' in full with no ambiguous abbreviations.",
            ),
            RuleExample(
                requirement="The Temperature_Controller shall regulate Coolant_Temperature within ±1 degree Celsius.",
                passed=True,
                explanation="Avoids informal abbreviations and uses complete, unambiguous terminology.",
            ),
            RuleExample(
                requirement="During nominal op, the System shall alert the op within 2 sec of a Fault_Event.",
                passed=False,
                explanation="Uses ambiguous abbreviations ('op' for both operation and operator, plus 'sec').",
            ),
            RuleExample(
                requirement="The Temp_Ctrl shall reg. coolant temp. approx. every 5 mins.",
                passed=False,
                explanation="Relies on informal, undefined abbreviations ('Temp_Ctrl', 'reg.', 'temp.', 'approx.', 'mins').",
            ),
        ),
    ),
    Rule(
        id="R39",
        name="Style Guide",
        category=RuleCategory.UNIFORMITY,
        description=(
            "Use a project-wide style guide for individual need statements and "
            "requirement statements."
        ),
        notes=(
            "Organizational/set-level rule: enforce pre-defined patterns, "
            "mandatory 'shall' usage, attributes, glossary capitalization, layout, "
            "and numbering defined in the organization's style guide or RMT schema."
        ),
        examples=(
            RuleExample(
                requirement="When Over_Temperature is detected, the Thermal_Controller shall activate the Cooling_Fan within 500 ms.",
                passed=True,
                explanation="Adheres to consistent project style-guide conventions for pattern, 'shall', and glossary terms.",
            ),
            RuleExample(
                requirement="While in Diagnostic_Mode, the Sensor_Hub shall transmit Health_Status every 1000 ms per ICD-04.",
                passed=True,
                explanation="Follows standard capitalization, modal verb, unit formatting, and document reference conventions.",
            ),
            RuleExample(
                requirement="fan must turn on quick if things get too hot (see section above).",
                passed=False,
                explanation="Violates project style-guide conventions for capitalization, modal verb ('must' instead of 'shall'), and structure.",
            ),
            RuleExample(
                requirement="REQ_A: system will log errors. REQ-2: The System MUST save warnings!",
                passed=False,
                explanation="Mixes inconsistent ID numbering, capitalization, modal verbs ('will' vs 'MUST'), and punctuation.",
            ),
        ),
    ),
    Rule(
        id="R40",
        name="Decimal Format",
        category=RuleCategory.UNIFORMITY,
        description=(
            "Use a consistent format and number of significant digits for the "
            "specification of decimal numbers."
        ),
        notes=(
            "Use consistent decimal and thousands separators, always include a "
            "leading zero for numbers between -1 and 1 (e.g. '0.99', not '.99'), "
            "and keep significant digits consistent."
        ),
        examples=(
            RuleExample(
                requirement="The System shall consume less than or equal to 0.99 W.",
                passed=True,
                explanation="Uses consistent decimal notation with a leading zero ('0.99').",
            ),
            RuleExample(
                requirement="The System shall maintain Voltage between 4.50 V and 5.50 V.",
                passed=True,
                explanation="Uses a consistent decimal separator and the same number of significant digits ('4.50', '5.50').",
            ),
            RuleExample(
                requirement="The System shall consume less than or equal to .99 W.",
                passed=False,
                explanation="Omits the leading zero before the decimal separator ('.99').",
            ),
            RuleExample(
                requirement="The System shall operate between 1,000.50 W and 2.500,5 W.",
                passed=False,
                explanation="Mixes decimal/thousands separator conventions ('1,000.50' vs '2.500,5') and inconsistent decimal places.",
            ),
        ),
    ),
    Rule(
        id="R41",
        name="Related Needs and Requirements",
        category=RuleCategory.MODULARITY,
        description="Group related needs and requirements together.",
        notes=(
            "Set-level rule: group related statements together by type (e.g. "
            "safety, security), scenario, external interface, function, capability, "
            "or compliance to support completeness and conflict detection."
        ),
        examples=(
            RuleExample(
                requirement="Section 3.2 Safety Requirements groups all emergency-stop, fire-detection, and over-temperature requirements together.",
                passed=True,
                explanation="Groups related safety requirements together so omissions and conflicts are easily spotted.",
            ),
            RuleExample(
                requirement="All external interface requirements for the Radar_Subsystem are grouped under Section 4.1 Radar External Interfaces.",
                passed=True,
                explanation="Organizes requirements by shared external interface relationship.",
            ),
            RuleExample(
                requirement="Braking safety requirements are scattered randomly across UI layout, packaging, and billing sections.",
                passed=False,
                explanation="Fails to group related requirements together, making completeness and consistency reviews difficult.",
            ),
            RuleExample(
                requirement="Performance requirements for the same Login function are placed in five unrelated chapters with no grouping.",
                passed=False,
                explanation="Separates requirements originating from the same function instead of grouping them together.",
            ),
        ),
    ),
    Rule(
        id="R42",
        name="Structured Sets",
        category=RuleCategory.MODULARITY,
        description=(
            "Conform to a defined structure or template for organizing sets of "
            "needs and requirements."
        ),
        notes=(
            "Set-level rule: organize requirement sets according to an agreed "
            "outline or template (e.g. Function, Fit/Operational, Quality/-ilities, "
            "Form, Compliance) to reduce cognitive load and support traceability."
        ),
        examples=(
            RuleExample(
                requirement="The System Requirement Specification follows the standard template: 1. Function, 2. Fit (Operational), 3. Quality (-ilities), 4. Form, 5. Compliance.",
                passed=True,
                explanation="Conforms to a clearly defined structural template for organizing the entire requirement set.",
            ),
            RuleExample(
                requirement="The Software Requirements Set is organized using the project's IEEE 29148 schema with traceable functional, interface, and quality sections.",
                passed=True,
                explanation="Uses an agreed standard outline to structure and manage the set consistently.",
            ),
            RuleExample(
                requirement="A flat, unnumbered dump of 250 requirements ordered only by the date each author typed them.",
                passed=False,
                explanation="Lacks any defined structure or template for organizing the requirement set.",
            ),
            RuleExample(
                requirement="Three subsystems each invent ad-hoc, incompatible section layouts with no common organizational template.",
                passed=False,
                explanation="Fails to conform to a defined, consistent template across the requirement sets.",
            ),
        ),
    ),
]

# Fast lookup table mapping rule IDs (e.g., "R1") to their Rule definitions.
RULES_BY_ID: dict[str, Rule] = {rule.id: rule for rule in RULES}

# Rules that apply to an entire set of requirements or project-wide artifacts
# (classification, duplicates, cross-requirement consistency, style, modularity)
# and therefore cannot be fully assessed on a single requirement in isolation.
SET_LEVEL_RULE_IDS: frozenset[str] = frozenset(
    {"R29", "R30", "R36", "R37", "R39", "R41", "R42"}
)

# Subset of the 35 rules applicable when evaluating a single requirement on its own.
SINGLE_REQUIREMENT_RULES: list[Rule] = [
    rule for rule in RULES if rule.id not in SET_LEVEL_RULE_IDS
]