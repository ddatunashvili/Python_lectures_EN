# pip install mypy
# mypy Lecture_08.py

#  3.5 ტიპის მითითება

def a(name: str) -> str:
    return name

def b(name: str) -> int:
    return name

print(a("david"))

def introduce(people: list[str]):
    return " ".join(str(i) for i in people)

print(introduce(["Gela","Merabi","Nugzari"]))