class SemanticNetwork:
    def __init__(self):
        self.relations = []

    def add_relation(self, subj, rel, obj):
        self.relations.append((subj.lower(), rel.lower(), obj.lower()))

    def query(self, entity, rel):
        entity, rel = entity.lower(), rel.lower()
        for s, r, o in self.relations:
            if s == entity and r == rel:
                return f"{entity.title()} --[{rel}]--> {o.title()} (Direct)"
        for s, r, parent in self.relations:
            if s == entity and r == "is_a":
                inherited = self.query(parent, rel)
                if inherited:
                    return f"{inherited} (Inherited via {parent.title()})"
        return None

sn = SemanticNetwork()
sn.add_relation("Animal", "has", "Cells")
sn.add_relation("Bird", "is_a", "Animal")
sn.add_relation("Bird", "has", "Wings")
sn.add_relation("Bird", "can", "Fly")
sn.add_relation("Penguin", "is_a", "Bird")
sn.add_relation("Penguin", "can", "Cannot Fly")
sn.add_relation("Sparrow", "is_a", "Bird")

for entity, prop in [("Sparrow", "can"), ("Sparrow", "has"), ("Penguin", "can"), ("Penguin", "has")]:
    print(f"Query({entity}, {prop}): {sn.query(entity, prop)}")