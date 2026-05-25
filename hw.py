ch = input("Enter sting:")
if ch >= "a" and ch <= "z":
    print("it is alphabet")
elif ch >= "A" and ch <= "Z":
    print("it is alphabet")
else:
    print("not alphabet")

print("ASCII code is",ord(ch))