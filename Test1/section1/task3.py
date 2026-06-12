""""Create a Hybrid Inheritance program: (3 Marks)
• Father: property(), business()
• Son(Father): study()
• Daughter(Father): dance()
• GrandChild(Son, Daughter): gaming()
Create object of GrandChild and call ALL methods."""

class Father:
    def property(self):
        print("Father's property")

    def business(self):
        print("Father's business")


class Son(Father):
    def study(self):
        print("Son is studying")


class Daughter(Father):
    def dance(self):
        print("Daughter is dancing")


class GrandChild(Son, Daughter):
    def gaming(self):
        print("Grandchild is gaming")


a = GrandChild()
a.property()
a.business()
a.study()
a.dance()
a.gaming()