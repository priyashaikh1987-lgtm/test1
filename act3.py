class dog:
    def __init__(self, breed, color):
        self.breed = breed
        self.color = color

    def __str__(self):
        return f"{self.color} {self.breed}"

onj1 = dog("golden retriever", "golden")
onj2 = dog("pitbull", "brown")

print("a golden retriever is", onj1)
print("a pitbull is", onj2)