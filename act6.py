class revese:
    def __init__(self,input):
        self.input = input
        self.reverse = self.input[::-1]
    def __str__(self):
        return self.reverse
text = input("enter a text to be reversed: ")
xtext = revese(text)
print("the reversed text is ",xtext)