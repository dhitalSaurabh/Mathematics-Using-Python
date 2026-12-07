class Frame:
    def __init__(self, name, parent=None, slots=None):
        self.name = name
        self.parent = parent
        self.slots = slots or {}

    def get_slot(self, slot_name):
        if slot_name in self.slots:
            return self.slots[slot_name]
        return self.parent.get_slot(slot_name) if self.parent else "Unknown"

university = Frame("University", slots={"Affiliation": "Tribhuvan University", "Country": "Nepal"})
bca = Frame("BCA_Program", parent=university, slots={"Semester": "7th Semester", "Credits_Total": 126})
ai_course = Frame("CACS410_AI", parent=bca, slots={"Course_Code": "CACS410", "Credits": 3})

for slot in ["Course_Code", "Credits", "Semester", "Affiliation", "Country"]:
    print(f"{slot:<15}: {ai_course.get_slot(slot)}")