first = input("First string: ").replace(" ", "").lower()
second = input("Second string: ").replace(" ", "").lower()
print("Anagrams" if sorted(first) == sorted(second) else "Not anagrams")
