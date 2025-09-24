eng_jpn_dict = {"apple": "りんご","orange": "みかん","peach": "もも"}

eng_jpn_dict["apple"] ="林檎"


print(eng_jpn_dict["orange"])
eng_jpn_dict["lemon"]= "檸檬"

print(eng_jpn_dict)

deleted_fruit = eng_jpn_dict.pop("orange")
print(deleted_fruit)

print(eng_jpn_dict)
