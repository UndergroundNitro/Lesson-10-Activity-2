str = input("Enter a string to reverse: ")
reversed_str = ""
for i in str:
    reversed_str = i + reversed_str # type: ignore
print(f"The reversed string is: {reversed_str}") # type: ignore