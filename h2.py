paragraph = """This Python course teaches beginners the basics of Python programming.
The course covers variables, loops, functions, and simple projects."""

print(len(paragraph))
print(paragraph[0])
print(paragraph[-1])
print(paragraph[:50])

print(paragraph.replace("Python", "PYTHON"))
print(paragraph.lower())

paragraph = paragraph.strip()
words = paragraph.split()
print(words)

print("The word 'course' is found." * ("course" in paragraph.lower()))

print("The course description is {} characters long and has {} words.".format(len(paragraph), len(words)))