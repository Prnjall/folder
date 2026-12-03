class ExpertSystem:
    def __init__(self):
        self.facts = {}
        self.rules = []
        self.derived_facts = []

    def add_fact(self, fact, value):
        self.facts[fact] = value

    def add_rule(self, conditions, conclusion):
        self.rules.append({'conditions': conditions, 'conclusion': conclusion})

    def check_rule(self, rule):
        for fact, required_value in rule['conditions'].items():
            if fact not in self.facts or self.facts[fact] != required_value:
                return False
        return True

    def forward_chain(self):
        changed = True
        iteration = 0
        print("\n" + "=" * 70)
        print("FORWARD CHAINING INFERENCE ENGINE")
        print("=" * 70)
        print("\nInitial Facts:")
        for fact, value in self.facts.items():
            print(f"  {fact}: {value}")
        while changed:
            changed = False
            iteration += 1
            print(f"\n--- Iteration {iteration} ---")
            for rule in self.rules:
                if self.check_rule(rule):
                    conclusion = rule['conclusion']
                    if conclusion not in self.derived_facts:
                        self.derived_facts.append(conclusion)
                        changed = True
                        print(f"✓ Rule fired: {conclusion}")
                        print(f"  Conditions met: {rule['conditions']}")
            if not changed:
                print("No new facts derived. Inference complete.")
        return self.derived_facts

    def display_diagnosis(self):
        print("\n" + "=" * 70)
        print("DIAGNOSIS RESULTS")
        print("=" * 70)
        if self.derived_facts:
            print("\nPossible Diagnoses:")
            for i, diagnosis in enumerate(self.derived_facts, 1):
                print(f"  {i}. {diagnosis}")
        else:
            print("\nNo matching diagnosis found based on symptoms.")
        print("\n" + "=" * 70)

def add_rules(system, include_recommendations=True):
    system.add_rule({'fever': True, 'cough': True, 'sore_throat': True}, 'Diagnosis: Common Cold')
    system.add_rule({'fever': True, 'cough': True, 'body_ache': True, 'chills': True}, 'Diagnosis: Flu (Influenza)')
    system.add_rule({'fever': True, 'cough': True, 'shortness_of_breath': True, 'chest_pain': True}, 'Diagnosis: Pneumonia')
    system.add_rule({'fever': True, 'cough': True}, 'Diagnosis: Possible Respiratory Infection')
    system.add_rule({'fever': True}, 'Recommendation: Monitor temperature closely')
    if include_recommendations:
        system.add_rule({'cough': True}, 'Recommendation: Drink warm liquids and rest')

print("\n" + "#" * 70)
print("MEDICAL DIAGNOSIS EXPERT SYSTEM")
print("#" * 70)
expert_sys = ExpertSystem()
add_rules(expert_sys)
print("\nPatient Symptoms:")
symptoms = {'fever': True, 'cough': True, 'sore_throat': True, 'body_ache': False, 'chills': False, 'shortness_of_breath': False, 'chest_pain': False}
for symptom, present in symptoms.items():
    expert_sys.add_fact(symptom, present)
    status = "Present" if present else "Absent"
    print(f"  {symptom}: {status}")
expert_sys.forward_chain()
expert_sys.display_diagnosis()

print("\n\n" + "#" * 70)
print("EXAMPLE 2: DIFFERENT PATIENT WITH DIFFERENT SYMPTOMS")
print("#" * 70)
expert_sys2 = ExpertSystem()
add_rules(expert_sys2, False)
print("\nPatient 2 Symptoms:")
symptoms2 = {'fever': True, 'cough': True, 'sore_throat': False, 'body_ache': True, 'chills': True, 'shortness_of_breath': False, 'chest_pain': False}
for symptom, present in symptoms2.items():
    expert_sys2.add_fact(symptom, present)
    status = "Present" if present else "Absent"
    print(f"  {symptom}: {status}")
expert_sys2.forward_chain()
expert_sys2.display_diagnosis()
