
print("enter marks obtained in 5 subjects:")
a = int(input())
b = int(input())
c = int(input())
d = int(input())
e = int(input())
tot = a + b + c + d + e
avg = tot/5
if avg >= 91 and avg<= 100:
    print("your grade is a1")
elif avg >=81 and avg <=91:
    print(" your grade is a2")
elif avg >=71 and avg <=81:
    print(" your grade is b1")
elif avg >=61 and avg <=71:
    print(" your grade is b2")
elif avg >=33 and avg <=51:
    print(" your grade is c1")
elif avg >=0 and avg <=33:
    print(" your grade is c2")
else:
    print("invalid input")
