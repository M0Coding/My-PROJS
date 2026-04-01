class ChemistryGuide:
    def __init__(self):
        # قاعدة بيانات مصغرة للعناصر (يمكنك إضافة المزيد)
        self.elements = {
            "H": {"name": "Hydrogen", "atomic_number": 1, "mass": 1.008},
            "O": {"name": "Oxygen", "atomic_number": 8, "mass": 15.999},
            "Pb": {"name": "Lead", "atomic_number": 82, "mass": 207.2} 
        }

    def get_element_info(self, symbol):
        symbol = symbol.capitalize()
        if symbol in self.elements:
            info = self.elements[symbol]
            return f"Element: {info['name']} | Atomic Number: {info['atomic_number']} | Mass: {info['mass']}"
        else:
            return "Element not found in the database."

# تجربة الكود
guide = ChemistryGuide()
print(guide.get_element_info("pb"))
print(guide.get_element_info("O"))