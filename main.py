class student:
    def __init__(self,grade):
        self.grade=grade
    def display(self):
        print("I got ",self.grade,"on the math test")
a=student("a")
a.display()