from typing import List, Dict

create_dict = {}

def create_dict(name: str, age: int) -> Dict[str, int]:
    return {name: age}


def list_to_dict(words: List[str]) -> Dict[str, int]:
    list_to_dict = {}
    for i, word in enumerate(words):
        list_to_dict[word] = i
    return list_to_dict



# don't modify code below this line
print(create_dict("Alice", 25))
print(create_dict("Jane", 35))
print(create_dict("Joe", 45))

print(list_to_dict(["Alice", "Jane", "Joe"]))
print(list_to_dict(["Apple", "Banana", "Watermelon", "Pineapple"]))
