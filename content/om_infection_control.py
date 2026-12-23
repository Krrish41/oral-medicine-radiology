# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 3 (Infection Control in Dental Office, PDF p40-46).
Every fact carries its PDF page. Misprints and places where the chapter disagrees with itself are kept and marked.


Topics
 1. Transmission of Infection in the Dental Office
 2. Standard Precautions and Classification of Surfaces
 3. Dental Unit Design, Patient Evaluation and Barrier Protection
 4. Hand Hygiene
 5. Sanitization and Disinfection
 6. Sterilization
 7. Dental Waste and Sharps
 8. Training, Immunization, Waterlines, Mouth Rinses and Infection Control in Radiography
"""


def _vq(*items):
    """'Question|Answer [TOM pNNN]' to the house viva string."""
    out = []
    for it in items:
        q, a = it.split("|")
        out.append(f"{q.strip()} (Answer: {a.strip()}.)")
    return out


def _cmp(title, headers, *rows):
    """Comparison table from pipe-separated rows."""
    return {"title": title, "headers": headers.split("|"), "rows": [r.split("|") for r in rows]}


def _sec(title, content):
    return {"title": title, "content": content}


_CAT = "Oral Medicine: Basics"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p46, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."
_KIND = {"L": "Long Essay (15 Marks)", "S": "Short Notes (5 Marks each)", "B": "Brief Answers (2 Marks each)"}


def _lq(asked, defs=(), head=_PRED):
    """First section: likely questions, then exact definitions as (name, quote, reference)."""
    head = _BOOK if any("(TB" in t for _, t in asked) else head
    s = head + "\n" + "\n".join(f"* **{_KIND[k]}:** {t}" for k, t in asked)
    if defs:
        s += "\n\n### Say It Word for Word\n" + "\n".join(f'* **{n}:** "{q}" *({r})*' for n, q, r in defs)
    return _sec("1. Likely Exam Questions & Definitions", s)


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    sections[-1]["content"] += f"\n\n**Must-draw:** {must_draw} " + _VIEW
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m03_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("transmission_infections", "Transmission of Infection in the Dental Office", _LONG, [
        "Needs a source, a mode of transmission and a route of entry (TOM p40).",
        "HBV: carriers 2 percent; saliva can transmit it (TOM p40).",
        "HIV: blood, semen, vaginal secretion, breast milk (TOM p41).",
        "Herpes: vesicle on the lip or infected saliva (TOM p41).",
        "Tuberculosis: cough and sneeze (TOM p41)."
    ], "Break any one link, source, mode or entry, and the infection stops (TOM p40).", [
        _lq([("L", "Discuss transmission of infection in the dental environment and the infections that can be transmitted."), ("S", "(a) Modes of transmission of infection; (b) Hepatitis B in the dental office; (c) Transmission of HIV."), ("B", "(1) Cross infection; (2) Index case; (3) Fomite; (4) Reservoir of herpes virus; (5) Four routes of entry.")]),
        _sec("2. Chain of Infection", """### Three Requirements *(TOM p40)*
Cross infection between patient and staff within a clinical environment needs:

| Link | Details |
| :--- | :--- |
| **Source of the agent** (bacteria, virus, fungi) | The person with the infection (**index case**). In dentistry: people with overt infection, people in the **prodromal** stage, and **healthy carriers** |
| **Mode of transmission** | The vehicle: **direct contact; indirect contact** (fomite, vector); **airborne** |
| **Route of entry** in the new host | Inhalation, ingestion, skin abrasion, mucous membrane |

The risk begins before the patient sits on the chair. Pathogens are no longer local, especially viruses: **herpes, hepatitis, HIV**."""),
        _sec("3. Viral Infections", """### Viral Hepatitis *(TOM p40-41)*
* Mainly **hepatitis B and C**. Hepatitis B has increased significantly in the past 20 years.
* Nearly all body fluids carry the virus; only **blood, saliva, semen and vaginal fluids** have been shown to be infectious.
* **2 percent** of the population are known carriers of HBV, which can be transmitted by saliva.
* **Risk factors:** occupation, place of residence, lifestyle, parenteral drug abuse. Healthcare personnel are on the list, but are at **low risk** if they follow standard precautions and have immunity by vaccination or acquired antibody.

### HIV and AIDS *(TOM p41)*
* Ranges from mild immune abnormality without signs to profound suppression with life-threatening infections and rare malignancies.
* **Transmission shown by:** blood, semen, vaginal secretions, breast milk.
* **Virus present but transmission not demonstrated:** saliva, tears, urine, bronchial secretions.

### Herpes Virus *(TOM p41)*
Herpes labialis, **herpetic whitlow**. Highly infectious; each virus is antigenically distinct. **Sulcular epithelium is the reservoir**. Spread by direct contact with a vesicular lesion of the lip or with saliva containing virus."""),
        _sec("4. Tuberculosis", """### Tuberculosis *(TOM p41)*
Common communicable disease, a major public health problem. **Mycobacterium tuberculosis** is a **resistant** organism and needs special consideration when choosing sterilization and disinfection. It spreads from **sputum and saliva** by coughing or sneezing."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Saliva: proven for hepatitis B, not demonstrated for HIV** *(TOM p40-41)*."""),
    ], [
        _cmp("Hepatitis B versus HIV Transmission (TOM p40-41)", "Fluid|Hepatitis B|HIV", "Blood, semen, vaginal fluid|Infectious|Infectious", "Saliva|Infectious|Not demonstrated", "Breast milk|Not named|Infectious"),
        _cmp("Direct versus Indirect versus Airborne (TOM p40)", "Mode|Vehicle", "Direct|Contact with lesion, blood or saliva", "Indirect|Fomite or vector", "Airborne|Aerosol, cough, sneeze"),
    ], "Chain of three links: source, mode, entry; under each its examples; scissors cutting one link.", [
        "Three requirements for transmission?|Source, mode of transmission and route of entry [TOM p40]", "What is the index case?|The person with the infection [TOM p40]", "Three human sources in dentistry?|Overt infection, prodromal stage and healthy carriers [TOM p40]", "Three modes of transmission?|Direct contact, indirect contact and airborne [TOM p40]", "Four routes of entry?|Inhalation, ingestion, skin abrasion and mucous membrane [TOM p40]", "Which hepatitis viruses matter most?|B and C [TOM p40]", "Carrier rate of HBV?|2 percent [TOM p40]", "Body fluids proven infectious for HBV?|Blood, saliva, semen and vaginal fluids [TOM p40]", "When is a health worker at low risk of HBV?|With standard precautions and immunity [TOM p41]", "Fluids that transmit HIV?|Blood, semen, vaginal secretions and breast milk [TOM p41]", "Has HIV spread by saliva been shown?|No [TOM p41]", "Reservoir of herpes virus?|Sulcular epithelium [TOM p41]", "Herpes of the finger?|Herpetic whitlow [TOM p41]", "How does tuberculosis spread?|Coughing or sneezing of sputum and saliva [TOM p41]", "Why does tuberculosis affect the choice of disinfectant?|The organism is resistant [TOM p41]"]),

    _topic("standard_precautions_surfaces", "Standard Precautions and Classification of Surfaces", _LONG, [
        "Universal: blood only; standard: all body fluids (TOM p41).",
        "Assume every patient is a carrier (TOM p41).",
        "Critical: penetrates tissue, sterilize (TOM p41).",
        "Semicritical: touches mucosa (TOM p41).",
        "Noncritical: intact skin; environmental: no patient contact (TOM p41)."
    ], "Ask what the instrument touches: blood, mucosa, skin or nothing. The answer gives the method (TOM p41).", [
        _lq([("L", "Enumerate the infection control procedures. (TB, first part) Add the classification of surfaces."), ("S", "(a) Standard precautions; (b) Classification of surfaces for infection control; (c) Rationale of infection control."), ("B", "(1) Universal precautions; (2) Critical items; (3) Semicritical items; (4) Three objectives of infection control; (5) Environmental surface.")],
            [("Critical surface", "It is a surface that penetrates the tissue and contact blood.", "TOM p41"), ("Semicritical surface", "This is the surface which does not penetrate tissue but comes in contact with mucous membrane only.", "TOM p41"), ("Noncritical surface", "They include the surface which neither penetrates tissue nor contact with mucous membrane. There is only contact with intact skin.", "TOM p41")]),
        _sec("2. Standard Precautions", """### From Universal to Standard *(TOM p41)*
Earlier advice looked only at **blood-borne pathogens: universal precautions**. Since other body fluids also carry infection, the all-inclusive term is now **standard precautions**.

* Prevents transmission within the clinic and **assumes that all patients are carriers** of infectious disease.
* Every person working in a hospital or practice has a **legal duty** to take all necessary steps to protect themselves, colleagues and patients."""),
        _sec("3. Rationale", """### Objectives *(TOM p41)*
Awareness of blood-borne viruses (**hepatitis B, C, D and HIV**) made this important.
1. Reduce available pathogenic microorganisms and prevent infection.
2. Eliminate cross contamination.
3. Apply standard precautions: treat **each patient as a source** of infection.

### Success Needs *(TOM p41)*
* Understanding of basic principles.
* Systems that are effective and **compliance friendly**.
* Updated knowledge of new infections: **bird flu, H1N1, influenza**, multiple resistant strains of bacteria.

### Protocol Heads *(TOM p41)*
Dental unit design, patient evaluation, personal and barrier protection, hand hygiene, disinfection and sterilization, waste disposal, formal education and training, immunization, water quality."""),
        _sec("4. Classification of Surfaces", """### Four Classes *(TOM p41)*

| Class | Contact | Examples | Treatment |
| :--- | :--- | :--- | :--- |
| **Critical** | Penetrates tissue, contacts blood | Scalpel blades, burs, extraction forceps, files, periodontal instruments, surgical drains, dental explorer, periodontal probes, biopsy punch, endodontic file and reamer, implants | **Sterilization**: autoclave, chemicals, dry heat |
| **Semicritical** | Mucous membrane only | Mouth mirrors, handpiece, anesthetic syringe, chip syringes, amalgam condenser, impression trays, air/water syringe tips, high volume evacuator tips | **High level disinfection and sterilization** |
| **Noncritical** | Intact skin only | Chair light handles, instrument trays, high touch work surface, bracket tables (printed tales), chair control, dental chairs | **Intermediate level disinfection**: hydrogen peroxide bases, phenols, iodophores |
| **Environmental** | None directly; soiled by the care provider | Floor, door handles | **Sanitization** |

**American Dental Association** *(TOM p44)*: critical devices are sterilized after each use or discarded. Semicritical items are sterilized if heat tolerant; if heat sensitive, at least high-level disinfection. **Handpieces** can be contaminated internally: heat sterilize after each patient; one that cannot be heat sterilized should not be used."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Handpiece is semicritical by contact, yet must be heat sterilized** *(TOM p41, p44)*."""),
    ], [
        _cmp("Universal versus Standard Precautions (TOM p41)", "Point|Universal|Standard", "Fluids|Blood|All body fluids", "Patient|Risk of blood-borne disease|Everyone treated as a carrier"),
        _cmp("Critical versus Semicritical versus Noncritical (TOM p41)", "Class|Touches|Example", "Critical|Tissue and blood|Scalpel blade", "Semicritical|Mucosa|Mouth mirror", "Noncritical|Intact skin|Chair light handle"),
    ], "Ladder of four steps: critical, semicritical, noncritical, environmental, with an instrument and its method on each step.", [
        "Older term based on blood only?|Universal precautions [TOM p41]", "Why was it replaced?|Other body fluids also carry infection [TOM p41]", "Basic assumption of standard precautions?|All patients are carriers [TOM p41]", "Three objectives of infection control?|Reduce pathogens, eliminate cross contamination and treat each patient as a source [TOM p41]", "Define a critical surface?|It penetrates tissue and contacts blood [TOM p41]", "Three critical items?|Scalpel blade, bur and extraction forceps [TOM p41]", "Is a periodontal probe critical?|Yes [TOM p41]", "Three semicritical items?|Mouth mirror, impression tray and amalgam condenser [TOM p41]", "Three noncritical items?|Chair light handle, chair control and instrument tray [TOM p41]", "Agents for noncritical surfaces?|Hydrogen peroxide bases, phenols and iodophores [TOM p41]", "Treatment of floors and door handles?|Sanitization [TOM p41]", "Heat-sensitive semicritical item?|At least high-level disinfection [TOM p44]", "How is a handpiece treated?|Heat sterilized after each patient [TOM p44]", "Who advises that critical devices be sterilized after each use or discarded?|The American Dental Association [TOM p44]", "Name two new infection challenges?|Bird flu and H1N1 [TOM p41]"]),

    _topic("unit_design_barrier_protection", "Dental Unit Design, Patient Evaluation and Barrier Protection", _LONG, [
        "Work flows from clean to contaminated zone (TOM p41).",
        "No carpet in clinical or reprocessing areas (TOM p41).",
        "Gloves: single use, never washed (TOM p42).",
        "Mask: cover nose and mouth; touch strings only (TOM p42).",
        "Rubber dam limits splash and spatter (TOM p42)."
    ], "Remove the gown before you eat, drink, rest or leave (TOM p42).", [
        _lq([("L", "Write in detail about protection against aerosol and spatter. (TB)"), ("S", "(a) Barrier protection; (b) Rules for face masks; (c) Clean and contaminated zones; (d) Gloves."), ("B", "(1) Two commonest sources of aerosol; (2) Role of rubber dam; (3) Why are gloves not washed; (4) Protective eyewear; (5) Footwear.")]),
        _sec("2. Unit Design and Patient Evaluation", """### Dental Unit Design *(TOM p41)*
Well lit, well ventilated, uncluttered and easily cleaned. The operatory and instrument reprocessing room have clearly defined zones.

| Zone | Areas |
| :--- | :--- |
| **Clean** | Office, staff room, waiting and reception areas; storage of supplies and sterilized instruments |
| **Contaminated** | Areas soiled with material from patient care; instrument cleaning area |

* Work flows **from clean to contaminated**; contaminated instruments never re-enter clean areas.
* Sterilization section: sterilizers and supplies, with space for **loading, unloading and cool down**.
* **Floor:** non-slip, sealed joins. **No carpet** in clinical, laboratory or reprocessing areas; it is not impervious.

### Patient Evaluation *(TOM p41)*
Thorough medical and dental history, **updated at each recall visit**."""),
        _sec("3. Gloves and Masks", """### Barrier Protection *(TOM p41-42)*
Gloves, mask, eyewear, gown. Staff must be given the equipment and **taught to use it**.

### Gloves *(TOM p42)*
* For invasive procedures and any risk of exposure to blood, body fluids, secretions, excretions, sharp or contaminated instruments.
* **Single use**; disposed of as clinical waste.
* **Not washed** between patients: soap may damage them, and an unnoticed puncture keeps body fluid on the skin for long.
* Inspect periodically; if torn, change at once and wash hands. The figure advises **double gloves** while examining.

### Face Masks *(TOM p42)*
Commonest sources of aerosol: **high speed air rotor handpiece and ultrasonic scaler**. Aerosols carry bacteria and fungi of saliva and biofilm, and viruses of blood. Wear a **fluid-resistant surgical mask**.

| Must | Must not |
| :--- | :--- |
| Be fitted as the maker instructs: both tie strings, adapted to the bridge of the nose | Be touched by hand while worn |
| Cover nose and mouth, unfolded over chin and upper neck | Hang loosely round the neck while walking about |
| Be removed by strings and loops only | Be kept on: discard as soon as practicable after use |"""),
        _sec("4. Clothing, Eyewear, Dam and Footwear", """### Other Barriers *(TOM p42)*

| Barrier | Rule |
| :--- | :--- |
| **Protective clothing** (gown, coat, uniform; reusable or disposable) | When aerosol, splatter or contamination is likely. Change when visibly soiled or after repeated exposure. Remove before eating, drinking, a break or leaving, and at the end of the day |
| **Eyewear, face shield** | With **side protection**; stops spatter, solutions and chemicals reaching the eyes; for risk of penetrating injury or aerosol |
| **Rubber dam** | Excellent barrier; limits bacterial splash and splatter of saliva and blood. Use whenever possible *(TOM p42-43)* |
| **Footwear** | **Enclosed**: protects from dropped sharps and spilt chemicals |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Aerosol and spatter answer:** mask, eyewear, face shield, gown, rubber dam, and a pre-procedural rinse *(TOM p42, p45)*."""),
    ], [
        _cmp("Clean versus Contaminated Zone (TOM p41)", "Zone|Example|Flow", "Clean|Sterile storage, office|Start here", "Contaminated|Instrument cleaning area|End here"),
        _cmp("Which Barrier Protects What (TOM p42)", "Barrier|Protects", "Gloves|Hands", "Mask|Nose and mouth", "Eyewear|Eyes", "Rubber dam|Air and operator, at the source"),
    ], "Dentist with cap level labels: eyewear, mask, gown, gloves, closed shoes; beside it an arrow from clean to contaminated zone.", [
        "Direction of work flow?|From clean to contaminated zone [TOM p41]", "Name two clean areas?|Reception and sterile storage [TOM p41]", "Why no carpet?|It is not impervious [TOM p41]", "Floor of the operatory?|Non-slip with sealed joins [TOM p41]", "When is history updated?|At each recall visit [TOM p41]", "Four barriers?|Gloves, mask, eyewear and gown [TOM p41]", "Why are gloves not washed?|Soap may damage them and fluid may reach the skin [TOM p42]", "What if a glove tears?|Change it at once and wash the hands [TOM p42]", "Two commonest sources of aerosol?|Air rotor handpiece and ultrasonic scaler [TOM p42]", "Type of mask needed?|Fluid-resistant surgical mask [TOM p42]", "How is a mask removed?|By the strings and loops only [TOM p42]", "When is the gown removed?|Before eating, drinking, breaks or leaving [TOM p42]", "Extra feature needed on eyewear?|Adequate side protection [TOM p42]", "What does a rubber dam limit?|Bacterial splash and splatter of saliva and blood [TOM p42]", "Type of footwear?|Enclosed [TOM p42]"]),

    _topic("hand_hygiene", "Hand Hygiene", _SHORT, [
        "Single most critical measure for reducing risk (TOM p43).",
        "Soap and water when visibly dirty; alcohol rub otherwise (TOM p43).",
        "Rub for 30 seconds, thumbs included (TOM p43).",
        "Before each patient, after gloves, after body fluids (TOM p43).",
        "Povidone-iodine 7.5 percent or chlorhexidine 4 percent (TOM p43)."
    ], "Gloves do not replace washing: wash when they come off (TOM p43).", [
        _lq([("L", "Discuss hand hygiene in the dental office."), ("S", "(a) Steps of handwashing; (b) Indications for hand hygiene; (c) Surgical scrub solutions."), ("B", "(1) Alcohol hand rub; (2) Time of rubbing; (3) Non-touch taps; (4) Wounds on the hand; (5) Strength of chlorhexidine scrub.")]),
        _sec("2. Why and When", """### Importance *(TOM p42-43)*
Microorganisms reach the hands by direct contact with patients or contaminated surfaces and colonize the **top layers of the skin**. Hand hygiene is considered the **single most critical measure** for reducing the risk of transmitting organisms to patients and doctor. (A line is missing on the page just before this sentence.)

### When *(TOM p43)*
* Before treating **each patient**.
* When **removing gloves** after care.
* Whenever hands have touched **body fluids**, contaminated surfaces or equipment.
* Gloved hands: washed under running water **before and after taking a radiograph**."""),
        _sec("3. With What", """### Agents *(TOM p43)*

| Hands | Agent |
| :--- | :--- |
| **Visibly dirty**, or soiled with blood | Nonantimicrobial or antimicrobial **soap and water** |
| **Not visibly soiled** | **Alcohol-based hand rub** can also be used |
| **Disinfectant scrub** | Povidone-iodine **7.5 percent** surgical scrub (printed "povidone-iodine and 7.5% surgical scrubs") or **chlorhexidine gluconate 4 percent** |

**Sink:** clean, preferably **non-touch taps**; never the sink used for instrument cleaning. Turn a touch tap with a **paper towel**."""),
        _sec("4. Steps", """### Five Steps *(TOM p43)*
1. Wet hands with **warm water**.
2. Dispense an adequate amount of soap.
3. Rub thoroughly, including the area around **thumb and finger, for 30 seconds**.
4. Rinse with warm water to remove the soap.
5. Dry with a proper towel.

### Wounds *(TOM p43)*
Cover open wounds with a **waterproof dressing**; avoid hand injury during procedures."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Wet, soap, rub 30 seconds, rinse, dry** *(TOM p43)*."""),
    ], [
        _cmp("Soap versus Alcohol Rub (TOM p43)", "Point|Soap and water|Alcohol rub", "Hands|Visibly dirty|Not visibly soiled"),
        _cmp("Two Scrub Solutions (TOM p43)", "Agent|Strength", "Povidone-iodine|7.5 percent", "Chlorhexidine gluconate|4 percent"),
    ], "Five step strip of hands: wet, soap, rub with a 30 second clock, rinse, towel.", [
        "Most critical single measure against spread?|Hand hygiene [TOM p43]", "Where do organisms settle on the hand?|Top layers of the skin [TOM p43]", "Agent for visibly dirty hands?|Soap and water [TOM p43]", "When may an alcohol rub be used?|When hands are not visibly soiled [TOM p43]", "How long is the rub?|30 seconds [TOM p43]", "Part often missed in the rub?|Around the thumb and finger [TOM p43]", "Temperature of the water?|Warm [TOM p43]", "Best kind of tap?|Non-touch [TOM p43]", "How to close a touch tap?|With a paper towel [TOM p43]", "Which sink must not be used?|The one for cleaning instruments [TOM p43]", "Povidone-iodine strength?|7.5 percent [TOM p43]", "Chlorhexidine scrub strength?|4 percent [TOM p43]", "Three moments for hand hygiene?|Before each patient, after gloves and after body fluid contact [TOM p43]", "Open wound on the hand?|Waterproof dressing [TOM p43]"]),

    _topic("sanitization_disinfection", "Sanitization and Disinfection", _LONG, [
        "Three levels: sanitization, disinfection, sterilization (TOM p43).",
        "Cleaning first: debris blocks later steps (TOM p43).",
        "Ultrasonic cleaner: cavitation and implosion (TOM p44).",
        "Disinfection leaves spores (TOM p44).",
        "Disinfectants may be combined: peroxide with peracetic acid (TOM p44)."
    ], "You can clean without sterilizing, but you cannot sterilize without cleaning (TOM p43).", [
        _lq([("L", "Describe the levels of decontamination of instruments."), ("S", "(a) Methods of decontamination (TB); (b) Ultrasonic cleaning; (c) Chemical disinfectants."), ("B", "(1) Sanitization; (2) Disinfection; (3) Why presoak instruments; (4) Five chemical disinfectants; (5) Mechanical cleaners.")],
            [("Disinfection", "This is the process by which pathogenic microorganisms are removed from the surface without removing bacterial spores.", "TOM p44")]),
        _sec("2. Sanitization", """### Cleaning *(TOM p43)*
Done by washing the surface with **soap and water or detergent**. (The first line of this section is missing on the page, so no exact definition can be quoted.)

* Thorough cleaning is needed **before** disinfection and sterilization: organic and inorganic matter left behind interferes with both.
* Soil **dries or bakes** onto instruments, is hard to remove and makes later steps ineffective.
* **Presoak or rinse** surgical instruments to prevent drying of blood and to soften or remove it.

### Mechanical Cleaners *(TOM p43-44)*
Ultrasonic cleaner, washer decontaminator, washer disinfector, washer-sterilizer.

**Ultrasonic cleaning:** waves of acoustic energy in aqueous solution remove soil by **cavitation and implosion**, disrupting the bonds that hold particles to the surface."""),
        _sec("3. Disinfection", """### Use and Agents *(TOM p44)*
For articles that **do not penetrate** mucous membrane or skin. By chemical germicides, radiation, ultraviolet rays or heat.

| Group | Agents |
| :--- | :--- |
| **Alcohols and aldehydes** | Alcohols, formaldehyde, glutaraldehyde, ortho-phthalaldehyde |
| **Halogens** | Chlorine and chlorine compounds, iodophors |
| **Oxidizers** | Hydrogen peroxide, peracetic acid |
| **Others** | Phenolics, quaternary ammonium compounds |

(The grouping is added here; the agents are the book's.) Used alone or combined, such as **hydrogen peroxide with peracetic acid**."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Spores survive disinfection, not sterilization** *(TOM p44)*."""),
    ], [
        _cmp("Sanitization versus Disinfection versus Sterilization (TOM p43-44)", "Level|What goes|Spores", "Sanitization|Soil and debris by washing|Remain", "Disinfection|Pathogens|Remain", "Sterilization|All bacteria, fungi, viruses|Killed"),
        _cmp("Hand Cleaning versus Ultrasonic Cleaning (TOM p43-44)", "Method|Acts by", "Soap and water|Washing", "Ultrasonic|Cavitation and implosion"),
    ], "Three beakers: washed, disinfected with spores left, sterile; and an ultrasonic bath with bubbles on an instrument.", [
        "Three levels of decontamination?|Sanitization, disinfection and sterilization [TOM p43]", "How is sanitization done?|Washing with soap and water or detergent [TOM p43]", "Why clean first?|Remaining matter interferes with disinfection and sterilization [TOM p43]", "Why presoak instruments?|To stop blood drying and to soften it [TOM p43]", "How does an ultrasonic cleaner work?|By cavitation and implosion [TOM p44]", "Which energy does it use?|Acoustic energy in water [TOM p44]", "Name three other mechanical cleaners?|Washer decontaminator, washer disinfector and washer-sterilizer [TOM p44]", "Define disinfection?|Removal of pathogens without removing bacterial spores [TOM p44]", "Which articles are disinfected?|Those that do not penetrate mucosa or skin [TOM p44]", "Four means of disinfection?|Chemical germicides, radiation, ultraviolet rays and heat [TOM p44]", "Two aldehydes?|Formaldehyde and glutaraldehyde [TOM p44]", "A useful combination?|Hydrogen peroxide and peracetic acid [TOM p44]", "An ammonium disinfectant?|Quaternary ammonium compounds [TOM p44]"]),

    _topic("sterilization_methods", "Sterilization", _LONG, [
        "Kills all bacteria, fungi, viruses and endospores (TOM p44).",
        "Autoclave: 121 C for 20 minutes (TOM p44).",
        "Hot air oven: 160 C, 1 hour; heading says 320 F, 2 hours (TOM p44).",
        "Glass bead: 210 to 230 C; handle not sterile (TOM p44).",
        "Glutaraldehyde 2 percent, activated, at least 6 hours (TOM p44)."
    ], "Steam beats dry heat because of its latent heat and better penetration (TOM p44).", [
        _lq([("L", "Define sterilization. Describe the methods of sterilization used in dentistry."), ("S", "(a) Moist heat sterilization (TB); (b) Instrument asepsis (TB); (c) Chemical sterilization; (d) Glass bead sterilizer."), ("B", "(1) Chemisterilant; (2) Principle of the autoclave; (3) Uses of the hot air oven; (4) Ethylene oxide aeration time; (5) Fault of the glass bead sterilizer.")],
            [("Sterilization", "Sterilization kills all bacteria, fungi, virus and bacterial endospores.", "TOM p44"), ("Chemisterilants", "Chemicals used as sterilizing agents are called chemisterilants.", "TOM p44")]),
        _sec("2. Methods", """### Classification *(TOM p44)*
Physical, chemical and physiochemical means. Main methods: **steam under pressure, dry heat, chemical**.

| Method | Setting | Use | Note |
| :--- | :--- | :--- | :--- |
| **Autoclave** | **121 C, at least 20 minutes** | General | Denatures and coagulates protein |
| **High pressure vacuum model** | **139 C, 5 minutes**, pressure printed as 332 lb (doubtful) | Practical, fast | |
| **Hot air oven** | **160 C, holding 1 hour**; the heading gives 320 F for **2 hours** | Glass articles, oils, greases, powders only | Pack loosely |
| **Glass bead sterilizer** | **210 to 230 C** | Washed root canal instruments and burs | **Handle is not sterilized** |
| **Ethylene oxide** | | Heat-sensitive equipment | Pack **dry**; aerate **24 hours** |
| **Glutaraldehyde** | **2 percent**, alkaline, at least **6 hours** | | Shorter time does not kill spores |
| **Microwave, ultraviolet** | | Other physical methods | |"""),
        _sec("3. Moist Heat", """### Autoclave: Why Steam Is Better *(TOM p44)*
* **Denatures and coagulates** microbial protein.
* Penetrates better and kills faster than dry heat, owing to the **latent heat of vaporization** in moist heat."""),
        _sec("4. Dry Heat and Chemicals", """### Hot Air Oven *(TOM p44)*
Denatures the proteins and makes the organism non-viable. 320 F equals 160 C, so the two entries agree in temperature and differ in **time** (conversion added here).

### Ethylene Oxide *(TOM p44)*
* A wet article forms a thin film of toxic **ethylene glycol**: pack dry.
* Aerate at least **24 hours**: gas residue can cause **hematological complications**.

### Glutaraldehyde *(TOM p44)*
Sold as 2 percent solution with an alkali activator; **only the alkaline solution is effective**.

### Pictured Equipment *(TOM p45)*
Ultraviolet sterilizer and **formalin chamber** (figures only)."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Numbers:** 121 and 20; 139 and 5; 160 and 60; 210 to 230; 2 percent and 6 hours; 24 hours aeration *(TOM p44)*."""),
    ], [
        _cmp("Moist Heat versus Dry Heat (TOM p44)", "Point|Autoclave|Hot air oven", "Temperature|121 C|160 C", "Time|20 minutes|1 hour (2 hours in the heading)", "Penetration|Better|Poorer", "Best for|General instruments|Glass, oils, greases, powders"),
        _cmp("Ethylene Oxide versus Glutaraldehyde (TOM p44)", "Point|Ethylene oxide|Glutaraldehyde", "Form|Gas|2 percent solution", "Key step|Dry pack, 24 hours aeration|Alkaline activator, 6 hours", "Danger|Glycol film, blood effects|Short contact leaves spores"),
    ], "Autoclave and hot air oven drawn as two boxes with temperature and time; glass bead pot with the handle outside.", [
        "Define sterilization?|Killing of all bacteria, fungi, viruses and bacterial endospores [TOM p44]", "What is a chemisterilant?|A chemical used as a sterilizing agent [TOM p44]", "Autoclave temperature and time?|121 C for at least 20 minutes [TOM p44]", "High pressure vacuum autoclave?|139 C for 5 minutes [TOM p44]", "Why is moist heat better?|Better penetration and faster killing from latent heat [TOM p44]", "Effect of moist heat on protein?|Denatures and coagulates [TOM p44]", "Hot air oven setting?|160 C for 1 hour [TOM p44]", "What time does the heading give for 320 F?|2 hours [TOM p44]", "What is the hot air oven used for?|Glass, oils, greases and powders [TOM p44]", "Glass bead temperature?|210 to 230 C [TOM p44]", "Fault of the glass bead sterilizer?|The handle is not sterilized [TOM p44]", "Ethylene oxide suits what?|Heat-sensitive equipment [TOM p44]", "Why pack dry for ethylene oxide?|A film of toxic ethylene glycol forms [TOM p44]", "Aeration time?|At least 24 hours [TOM p44]", "Strength of glutaraldehyde?|2 percent [TOM p44]", "Contact time to sterilize?|At least 6 hours [TOM p44]", "What activates it?|An alkali [TOM p44]"]),

    _topic("waste_sharps", "Dental Waste and Sharps", _LONG, [
        "Red: disinfect and recycle; yellow: incinerate (TOM p44).",
        "Blue puncture proof: sharps; black: domestic waste (TOM p44-45).",
        "Seven steps from recovery to minimization (TOM p44-45).",
        "The user of a sharp disposes of it (TOM p45).",
        "Disinfect every impression before pouring or disposal (TOM p45)."
    ], "Whoever uses the needle puts it in the box, at once (TOM p45).", [
        _lq([("L", "Discuss disposal of dental waste."), ("S", "(a) Color coding of waste bags; (b) Management of sharps; (c) Waste treatment and inertization."), ("B", "(1) Yellow bag; (2) Inertization; (3) Disposal of extracted teeth; (4) Sharps container; (5) Waste minimization.")]),
        _sec("2. Color Coding", """### Waste Segregation *(TOM p44-45)*

| Bag | Contents |
| :--- | :--- |
| **Red** | Waste that can be **disinfected and recycled** |
| **Yellow** | All infectious waste that requires **incineration** |
| **Blue** (puncture proof) | Sharps: needles, scalpels, glass, burs, acid etch tips, files, blades |
| **Black** | Domestic waste, drugs, medicines, non-hazardous waste |

These colors are the book's; current official rules may differ (extra note: check the latest national guideline)."""),
        _sec("3. Steps", """### Methods to Reduce Release *(TOM p44-45)*
1. **Recovery:** quantify and differentiate waste.
2. **Segregation:** different bags.
3. **Accumulation and storage.**
4. **Transportation:** special containers and vehicles.
5. **Treatment:** disinfection and decontamination, so waste is no longer a source of pathogens and is safe to handle.
6. **Disposal:** incineration, chemical disinfection, wet and dry thermal treatment.
7. **Inertization:** mixing with **cement and water**.
8. **Minimization:** reuse and recycle."""),
        _sec("4. Teeth, Chemicals and Sharps", """### Special Items *(TOM p45)*
* **Extracted teeth:** cleaned of blood and saliva, given to the patient; or wrapped in paper towel or a disposable cup in general waste.
* **Chemicals:** never into the drain before dilution or making safe.
* **Impressions:** disinfect before disposal or pouring the cast.

### Sharps *(TOM p45)*
Used syringes, needles, scalpels, blades. The **healthcare worker who uses them is responsible**.
* Dispose immediately, carefully, appropriately.
* Non-reusable needles go into a **puncture-resistant container** right after use.
* Keep the container away from **visitors and children**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Yellow burns, red returns, blue pricks, black is the home bin** *(TOM p44-45)*."""),
    ], [
        _cmp("Red versus Yellow Bag (TOM p44)", "Bag|Fate", "Red|Disinfected and recycled", "Yellow|Incinerated"),
        _cmp("Treatment versus Inertization (TOM p45)", "Step|Meaning", "Treatment|Disinfection and decontamination", "Inertization|Mixing with cement and water"),
    ], "Four bins in red, yellow, blue and black, each with its contents and fate.", [
        "Red bag?|Waste that can be disinfected and recycled [TOM p44]", "Yellow bag?|Infectious waste for incineration [TOM p44]", "Blue bag?|Sharps; it is puncture proof [TOM p44]", "Black bag?|Domestic waste, drugs and non-hazardous waste [TOM p45]", "Where do burs go?|Blue puncture proof bag [TOM p44]", "What is inertization?|Mixing waste with cement and water [TOM p45]", "Three ways of final disposal?|Incineration, chemical disinfection and thermal treatment [TOM p45]", "Purpose of waste treatment?|Waste is no longer a source of pathogens [TOM p45]", "What is done with an extracted tooth?|Given to the patient or wrapped and put in general waste [TOM p45]", "Rule for chemicals?|Never into the drain before dilution or making safe [TOM p45]", "Rule for impressions?|Disinfect before disposal or pouring [TOM p45]", "Who is responsible for a used needle?|The worker who used it [TOM p45]", "Container for needles?|Puncture-resistant sharps container [TOM p45]", "Where is it kept?|Out of reach of visitors and children [TOM p45]"]),

    _topic("training_water_radiography", "Training, Immunization, Waterlines, Mouth Rinses and Infection Control in Radiography", _LONG, [
        "Continued education on infection control, regularly (TOM p45).",
        "Vaccinate staff against preventable diseases (TOM p45).",
        "Flush lines 2 minutes at the start, 30 seconds between patients (TOM p45).",
        "Sterile irrigant for all surgery (TOM p45).",
        "Radiography: touch little, cover what you touch (TOM p45)."
    ], "In radiography a sheet of plastic wrap saves a round of disinfection (TOM p45).", [
        _lq([("L", "Discuss infection control in dental radiography."), ("S", "(a) Infection control in radiography; (b) Waterlines and water quality; (c) Immunization of dental staff; (d) Pre-procedural mouth rinse."), ("B", "(1) Flushing time of waterlines; (2) Barriers used on X-ray equipment; (3) Disinfectant for X-ray equipment; (4) Sterile irrigants; (5) Gloves of the radiographer.")]),
        _sec("2. Staff", """### Training *(TOM p45)*
All staff are trained in infection control, told of the hazards to themselves and those they can pass to patients. **Continued education** is held regularly.

### Immunization *(TOM p45)*
Staff are exposed to many common **vaccine preventable** diseases from patients and the community. Immunization substantially lowers the chance of catching them and of passing them to staff and patients."""),
        _sec("3. Water and Mouth Rinse", """### Waterlines *(TOM p45)*
Air and water lines entering the mouth (handpieces, ultrasonic scalers, air/water syringes) are flushed:
* at least **2 minutes** at the start of the day;
* **30 seconds** between patients.

**Sterile water or sterile saline** for all surgical procedures.

### Mouth Rinse *(TOM p45)*
Pre-procedural rinsing with an **antimicrobial solution** reduces the number of bacteria in the mouth."""),
        _sec("4. Radiography", """### Before *(TOM p45)*
Best method: **touch as few areas as possible**. Cover every surface that will be touched with **plastic wrap, plastic backed paper or aluminum foil**; then surface disinfectant is not needed afterwards.

### After *(TOM p45)*
* If not covered, the unit surface becomes contaminated with **blood and saliva**: clean with a disposable towel.
* Do not touch walls or other surfaces with contaminated gloves.
* **Diluted sodium hypochlorite** routinely for X-ray equipment and accessories, especially those **without stainless steel** parts; immediately after use and before the next patient.
* Radiographers wash hands **before and after** each patient and use a pair of **sterile latex or polythene gloves** for each."""),
        _sec("5. Viva Pearls & Must-Draw", """* **2 minutes in the morning, 30 seconds between patients** *(TOM p45)*."""),
    ], [
        _cmp("Covered versus Uncovered X-ray Unit (TOM p45)", "Unit|After the patient", "Covered|No surface disinfectant needed", "Uncovered|Clean, then diluted hypochlorite"),
        _cmp("Flushing Times (TOM p45)", "When|Time", "Start of the day|2 minutes", "Between patients|30 seconds"),
    ], "X-ray head, cone and switch wrapped in plastic; beside it a tap with 2 min and 30 s clocks.", [
        "How often is infection control education given?|Regularly, as a continued program [TOM p45]", "Why immunize dental staff?|They meet vaccine preventable diseases [TOM p45]", "Flushing at the start of the day?|At least 2 minutes [TOM p45]", "Flushing between patients?|30 seconds [TOM p45]", "Three devices with waterlines?|Handpiece, ultrasonic scaler and air/water syringe [TOM p45]", "Irrigant for surgery?|Sterile water or sterile saline [TOM p45]", "Purpose of a pre-procedural rinse?|To reduce the bacteria in the mouth [TOM p45]", "Best way to limit spread in radiography?|Touch as few areas as possible [TOM p45]", "Three covering materials?|Plastic wrap, plastic backed paper and aluminum foil [TOM p45]", "Benefit of covering?|No surface disinfectant is needed afterwards [TOM p45]", "Disinfectant for X-ray equipment?|Diluted sodium hypochlorite [TOM p45]", "For which parts especially?|Those without stainless steel [TOM p45]", "Gloves of the radiographer?|A sterile latex or polythene pair for each patient [TOM p45]"]),
]
