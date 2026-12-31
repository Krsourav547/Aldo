#Reverse string
str1="my name is sourav"
rev=""
for word in str1.split():
    res=""
    for ch in word:
        if ch not in res:
            res=ch+res
    rev= rev+ res+" "
print(rev.strip())

#-------------------------------
str2="automation"
v_count=0
c_count=0
for i in str2.lower():
    if i in "aeiou":
        v_count+=1
    else:
        c_count+=1
print("Vowel: ",v_count)
print("Consonant: ",c_count)

#-------------------------------
#Palindrom
str3="abcddcba"
rev=""
for i in str3:
    rev= i+rev
#print(rev.strip())

if rev==str3:
    print("Palindrom")
else:
    print("not palindrom")

#--------------------------------

str4="My, name is sourav"
rev=""
for i in str4.strip():
    if i == ",":
        rev= rev+i
    else:
        rev= i+rev
print(rev.strip())
