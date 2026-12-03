
class ExpertSystem:
    def __init__(self, facts, rules):
        self.facts = facts
        self.rules = rules
        self.derived = []

    def diagnose(self):
        changed = True
        while changed:
            changed = False
            for conditions, result in self.rules:
                if all(self.facts.get(c) == v for c, v in conditions.items()):
                    if result not in self.derived:
                        self.derived.append(result)
                        changed = True
                        print("Rule fired:", result)

        print("\nDiagnosis Results:")
        for result in self.derived:
            print("-", result)


rules = [
    ({'fever': True, 'cough': True, 'sore_throat': True}, "Common Cold"),
    ({'fever': True, 'cough': True, 'body_ache': True, 'chills': True}, "Flu"),
    ({'fever': True, 'cough': True, 'shortness_of_breath': True, 'chest_pain': True}, "Pneumonia"),
    ({'fever': True, 'cough': True}, "Possible Respiratory Infection"),
    ({'fever': True}, "Monitor temperature closely"),
    ({'cough': True}, "Drink warm liquids and rest")
]

facts = {
    'fever': True, 'cough': True, 'sore_throat': True,
    'body_ache': False, 'chills': False,
    'shortness_of_breath': False, 'chest_pain': False
}

print("Patient Symptoms:")
for s, v in facts.items():
    print(s, ":", "Present" if v else "Absent")

expert = ExpertSystem(facts, rules)
expert.diagnose()
