 # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

'''h='hasan'
m='ali'

h=[1,2,3,4,5]

for i in range(len(h)-1,len(h)-1-3,-1):
    h[i]=h[i]**2
print(h)'''
        




# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


'''f="abcdefghijklmnopqrstuvwxyz"    
k="this is not a pangram"
s="the quick brown fox jumps over the lazy dog"

al='abcdefghijklmnopqrstuvwxyz'

l={}
for i in al:
    if i in f:
        if i in l:
            l[i]+=1
        else:
            l[i]=1
    else:
        l[i]=0
    
if l[i]==0:
    print('False')
else:
    print('True')'''
   
  # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    
# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

h='hasan'
m='ali'

# h=[1,2,3,4,5]

# for i in range(len(h)-1,len(h)-1-3,-1):
#     h[i]=h[i]**2
# print(h)
        


'''numbers = [10,21, 20,100, 30, 40, 50]
even=0
odd=0

for i in numbers:
    if i%2==0:
        even+=1
    
    else:
        odd+=1
print(f"Even : {even}\nOdd : {odd}")'''


'''numbers = [1, 2, 3, 2, 4, 1, 5, 3]
n=[]
for i in numbers:
    if i not in n:
        n.append(i)
print(n)'''

# numbers = [1, 2, 3, 2, 4, 1, 5, 3]
# numbers.reverse()
# print(numbers)


'''
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
print(numbers[::-1])




numbers = [1, 2, 3, 2, 4, 1, 5, 3]
s=list(set(numbers))
print(s[-2])
'''

'''
numbers = [0, 1, 0, 3, 12, 0, 5]
l=[]
m=[]
for i in numbers:
    if i==0:
        l.append(i)
    else:
        m.append(i)


m.extend(l)
print(m)
'''


'''a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]


s=[]
for i in a:
    if i in b:
        s.append(i)
print(s)'''


'''
numbers = [1, 2, 2, 3, 3, 3, 4, 4]

n={}
for i in numbers:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)
'''

'''
s = "programming"
vow='aeiouAEIOU'
vow_count=0
cons=0

for i in s:
    if i in vow:
        vow_count+=1
    else:
        cons+=1
print(f"Vowel:{vow_count}\nCons:{cons}")
'''


'''s = "madam"
if s[::]==s[::-1]:
    print(True)
else:
    print(False)'''
    
'''s = "banana"
n={}

for i in s:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)'''

'''s = "programming"
g=[]
for i in s:
    if i not in g:
        g.append(i)
print(''.join(g))'''

# s = "aabbcde"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1


# l=[]
# for i in n:
#     if n.get(i)==1:
#         l.append(i)
# print(l[0])


'''
s = "Python is very powerful language"
m=s.split(' ')
k=[]
for i in m:
    k.append(i)

print(m[i],max(k))
'''




'''
s = "hello python world"
h=s.split(' ')
m=[]
for i in h:
    m.append(i[::-1])
print(' '.join(m))
'''

s = "Python is very powerful languages"
# m=s.split(' ')
# h={}

# for i in m:
#     h[i]=len(i)
# print(h)

# s = "A8B3C2"
# for i in range(0,len(s),2):
#     print(f"{s[i]*int(s[i+1])}",end='')

# '''numbers = [1, 2, 3, 2, 4, 5, 1, 3]
# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
        
# print(n)
        
# s=max(n,key=n.get)
# print(s)'''


     
        
        
 
# s = "mississippi"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# f=max(n,key=n.get)     
# print(f)
    
        
# numbers = [10, 50, 30, 80, 60, 80]
# numbers=set(numbers)
# numbers=list(numbers)
# print(numbers[-2])

# numbers = [10, 15, 20, 25, 30, 35, 40]
# count=0
# for i in numbers:
#     if i%2==1:
#         count+=i
#     else:
#         pass
# print(count)
# s = "programming"
# v='aeiouAEIOU'

# count=0

# for i in s:
#     if i in v:
#         count+=1
# print(count)
        
# numbers = [10, 45, 20, 80, 60, 80]   
# print(numbers)
# numbers=set(numbers)  
# numbers=list(numbers)
# numbers.sort()
# print(numbers[-2])

    
# numbers = [1, 2, 2, 3, 4, 4, 5]
# lst=[]
# for i in numbers:
#     if i not in lst:
#         lst.append(i)
# print(lst)

# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)
        
# d=[]
# for k,v in n.items():
#     if v>1:
#         d.append(k)
# print(d)


# for k,v in n.items():
#     if v>1:
#         print(f"{k}:{v}")

    
# s = "banana"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)


# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]

# c=set(a)
# d=set(b)

# h=c.intersection(d)
# print(list(h))

    
   
# num=153
# n=str(num)
# t=len(n)
# lst=[]
# for i in n:
#     lst.append(int(i)**t)
# print(lst)

# if sum(lst)==num:
#     print('arm num')
# else:
#     print('not a arm number')

# def arm():
#     num_str = input('enter no here: ')
#     num = int(num_str)
#     leng = len(num_str)
    
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == num:
#         print('Hasan')
#     else:
#         print('ali')

# arm()
 

# num = int(input('Enter number: '))

# def arm(n):
#     num_str = str(n)
#     leng = len(num_str)
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == n:
#         print('Hasan')
#     else:
#         print('ali')

# arm(num)



# def armstrong_check(num):
#     number = str(num)
#     len_num = len(number)

#     lst = []
#     for i in number:
#         lst.append(int(i) ** len_num)

#     if sum(lst) == num:
#         return 'yes'
#     else:
#         return 'no'
    
    
# "abcdef" -> "acebdf"
# "12345" -> "13524"

# s='12345' 
# even_lst=[]
# odd_lst=[]
# for i in range(0,len(s)):
#     if i%2==0:
#         even_lst.append(s[i])
#     elif i%2 !=0:
#         odd_lst.append(s[i])
# even_lst.extend(odd_lst)
# final=''.join(even_lst)
# print(final)


# '''>>> keys = ['apple', 'banana', 'cherry']
# >>> values = [10, 20, 30, 40]
# >>> make_dict_from_elems_in_index(keys, values, 1) 
# {'banana': 20}
# >>> make_dict_from_elems_in_index(keys, values, -1) 
# {'cherry': 40}'''

# def dat(data):
#     date=[]
#     suit_value={'S':1,'H':2,'D':3,'C':4}
#     rank_value={'A':1,'J':11,'Q':12,'K':13}
#     suit=data[-1]
#     rank=data[:-1]
#     if suit in suit_value:
#         date.append(int(suit_value[suit]))
#     if rank in rank_value:
#         date.append(int(rank_value[rank]))
#     else:
#         date.append(int(rank))
#     print(tuple((date)))

# dat('7H')
    
'''
>>> rotate_even([1,2,3,4,5,6],1)
[5,2,1,4,3,6]
>>> rotate_even([1,2,3,4,5,6,7,8],3)
[3,2,5,4,7,6,1,8]
'''

# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)


# s=rotate_even([1,2,3,4,5,6],1)
# print(s)

# s=[1,2,3,4,5,6]
# even=s[0::2]
# print(even)

# lst=[1,2,3,4,5,6,7]  
# even=[]
# for i in lst:
#     even.append(str(i))
#     print(type(i))
# print(even)   
    
# st=''.join(even)
# print(st)
    



# s='''
# 2
# Hello World
# Good Night'''
# vow='aeiouAEIOU'
# f=s.strip()
# for i in f:
#     if i not in vow:
#         z=f.replace(i,'#')
# print(z)
    

# s='hasan'
# for i in s:
#     if i=='a':
#         k=s.replace(i,'M')
# print(k)
       



# import random

# def guess_number():
#     num=int(input('enter Your number: '))
#     no=random.randint(1,5)
    
#     if num==no:
#         print('Congratulations You Guess Number')
#     else:
#         print('Retry')
#         print(f"Number was {no}")


# guess_number()




# '''
# >>> rotate_even([1,2,3,4,5,6],1)
# [5,2,1,4,3,6]
# >>> rotate_even([1,2,3,4,5,6,7,8],3)
# [3,2,5,4,7,6,1,8]
# '''


# def rotate_odd(lst:list,k:int):
#     odd_list=lst[1::2]
#     if lst:
#         k=k%len(odd_list)
#         rotate_list=odd_list[-k:]+odd_list[:-k]
#         lst[1::2]=rotate_list
#         return lst
#     else:
#         return 'Empty list'


# l=[1,2,3,4,5,6,7]
# s=rotate_odd(l,5)
# print(s)


# k=4
# s=[1,2,3,4,5,6,7]
# sum=[]

# for i in range(len(s)):
#     for j in range(i+1,len(s)):
#         if not i==j:
#             if s[i]+s[j]==8:
#                 sum.append((i,j))
# print(tuple(sum))


# s=input('''
#     1
#     hello from me
#     welcome
     
#     ''')
# vw='aeiouAEIOU'
# l=s.strip()
# for i in s:
#     if i not in vw:
#         s=s.replace(i,'#')
# print(s)



# def rotate_even(lst,k):
#     even=lst[0::2]
#     if even:
#         k=k%len(even)
#         rotate_even=even[-k:]+even[:-k]
#         result=list(lst)
#         result[0::2]=rotate_even
#         return result
#     else:
#         return list(lst)
        
# l=[1,2,3,4,5,6]       

# s=rotate_even(l,2)
# print(s)

 



# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)

# num=[3,1,2]
# print(num)
# print(sorted(num))
# print(num.sort())
 

# two='''2
# Python Programming
# Data Science''' 

# sp=two.split('\n')
# print(sp)
# vow='aeiouAEIOU'
# l=[]
# for i in sp[1:]:
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#                 l.append(j)
# print(''.join(l))
            
            
    
# two = '''2
# Python Programming
# Data Science'''

# sp = two.split('\n')
# vow = 'aeiou'

# for i in sp[1:]:
#     l = []  
    
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#             l.append(j)
    
#     print(''.join(l))
        

    
# def rv(n:str):
#     l=''
#     line=n.split('\n')
#     s=len(line)-2
#     for i in line[1:]:
#         for j in i[::-1]:
#             l+=j 
       
#     return l

# s=rv(two)
# print(s)
 

# result = -2 ** 2 + 5 // 2 * 3

# print(result)

# result = 3 + 2 > 7 - 4 and not 3 == 7
# print(result)

# Armstrong number checker: Check whether the input number is an Armstrong number (sum of its own digits each raised to the power of the number of digits equals the number itself).
# Name: armstrong_check
# Inputs: number:int
# Output: "yes" if it's an Armstrong number, "no" otherwise.



# def armstrong_check():
#     user_num=int(input())
#     str_num=str(user_num)
#     len_num=len(str_num)
#     lum=[]
#     for i in str_num:
#         lum.append(int(i)**len_num)
#     if sum(lum)==user_num:
#         return True
#     else:
#         return False
    
# f=armstrong_check()
# print(f)  
        

# def factorial(n:int):
#     total=1
#     for i in range(n):
#         total*=n-i
#     return total
    

# s=factorial(5)
# print(s)

# Vowel counter: Count the number of vowels in a string.
# Name: vowel_count
# Inputs: text:str
# Output: the count of vowels (as an integer).


# str_n=input()
# vow='aeiou'
# count=0
# for i in str_n:
#     if i.lower() in vow:
#         count+=1
# print(count)
        

# p=[3,6,9]
# q=p
# r=p.copy()
# s=p[:]

# q.append(12)
# r.insert(0,0)
# p.remove(6)

# print(p,q,r,s)

# >>> format_as_second_comma_first(('hello', 'python'))
# 'python, hello'
# >>> format_as_second_comma_first((1, 2))
# '2, 1'

# >>> rotate_list([1, 2, 3, 4, 5], 2)
# [4, 5, 1, 2, 3]

# s=[1, 2, 3, 4, 5]
# k=5
# # k=k%len(s) 

# t=s[-k:]+s[:-k]
# print(t)

# k=(1, 2, 3, 4, 5, 6)
# (2, 1, 4, 3, 6, 5)

# s=list(k)

# for i in range(0,len(s),2):
#     s[i],s[i+1]=s[i+1],s[i]
# print(tuple(s))
     
# s=([1, 2, 3], [3, 4, 5])
# {1, 2, 4, 5}

# l1=[1, 2, 3]
# l2=[3, 4, 5]

# result = set(l1) ^ set(l2)
# print(result)


# s1='aapple'
# s2='balal'
# l=[]

# for i in s1:
#     if i in s2:
#         if i not in l:
#             l.append(i)
# print(''.join(sorted(l)))

# s='''2
# Hello World
# Good Night'''

# l=[]

# for i in s.split('\n')[1:]:
#     l.clear()
#     for j in i:
#         if j.isalpha() and j.lower() not in 'aeiou':
#             l.append('#')
#         else:
#             l.append(j)
#     print(''.join(l))
    

# x=1
# def f():
#     x+=1
#     print(x)
# f()

# a = [1, 2, 3]
# b = [1, 2, 3]
# c = a

# print(a == b) 
# print(a is b)  
# print(c)

# result = None
# if result is None:
#     print("No value")

# def pat(n:int):
# #     for i in range(n,-1,-1):
# #         if i>0:
# #             print((n-i)*' '+"\\"+(i+i-1)*' '+'/')
# #         elif i==0:
# #             print((n-i)*' '+"X")
#     for i in range(1,n+1):
#         print((n-i)*' '+"/"+(i+i-1)*' '+'\\')
      
# pat(3)

# a=3
# b=4
# c=5

# if a<=b<=c and (a%2==0 or b%2==0):
#     if a**2+b**2==c**2:
#         print(True)
#     else:
#         print('not right')


        
# s='Hasankhant'

# for i in s[len(s)//2:]:
#     if i in 'Aa':
#         print(True)
   
# l='1a2h3j4k58'   
# even=l[0::2]
# odd=l[1::2]

# if even.isdigit() and odd.isalpha():
#     print(True)
# else:
#     print(False)


# s = "whenwhat"
# sec=s[len(s)//2:]
# k='Aa'

# if len(s)%2==0:
#     if 'a' in sec.lower():
#         print(True)
#     else: 
#         print(False)
    
                   
# passage = '''
# word1 Word2 word3 word4 text1 text2
# text3 Text4 word5 text5 word6
# python1 python2 Python3
# '''

# s=passage.split()
# print(s)

# f = [1, 2, 3, 4, 5, 6]

# if len(f)>3:
#     print(f[3:])
# else:
#     print(f.clear())

# with open('hsn.txt','r') as hsn:
#     hsn.write('hello from me \n')
#     hsn.writelines('i am from here')
#     hsn.write('you are good\n')
#     hsn.write('hi you are good')
    
# cont=hsn.read()
# print(cont)
  

# f="abcdefghijklmnopqrstuvwxyz"    
# k="this is not a pangram"
# s="the quick brown fox jumps over the lazy dog"

# al='abcdefghijklmnopqrstuvwxyz'

# l={}
# for i in al:
#     if i in f:
#         if i in l:
#             l[i]+=1
#         else:
#             l[i]=1
#     else:
#         l[i]=0
    
# if l[i]==0:
#     print('False')
# else:
#     print('True')
        
  
# books_data = [
#     ("978-3-16-148410-0", 150, "English", "Thriller"),
#     ("978-0-14-103620-2", 450, "Tamil", "Fantasy"),
#     ("978-1-4028-9467-2", 200, "English", "Fiction"),
#     ("978-0-393-04002-2", 350, "Hindi", "History"),
#     ("978-0-06-112008-4", 300, "English", "Fiction"),
#     ("978-1-60413-970-0", 175, "Bengali", "Mystery"),
#     ("978-0-7432-7356-5", 420, "English", "Science Fiction"),
#     ("978-1-56619-909-4", 100, "Tamil", "Romance"),
#     ("978-1-4088-4994-7", 270, "Telugu", "Biography"),
#     ("978-0-374-53243-2", 540, "English", "Thriller")
#     ]

# for i in books_data[0:2]:
#     if i[1]<200:
#         print(i)
    


# h= ("978-3-16-148410-0", 150, "English", "Thriller")

# for i in h:
#     print(i)


# s=['a','b','c','d','e','f','g','h']
# z=3
# idx=0

# while idx<len(s):
#     for i in range(z-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1
#     for i in range(z-1,0,-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1

# s="A man, a plan, a canal, Panama!"
# l=''
# for i in s:
#     if i.isalpha():
#         l+=i.lower()
# print(l)



# k=passage.splitlines()
# print(k)
# l=''.join(k)
# f=l.split(' ')

# dic={}

# for i in f:
#     if i[0] in dic:
#         dic[i[0]]+=1
#     else:
#         dic[i[0]]=1
# print(dic)

 

# employee_list = [
#    
#     {'employee_id': 2, 'tasks_completed': 60, 'hours_worked': 90},
#     {'employee_id': 3, 'tasks_completed': 60, 'hours_worked': 100},
#     {'employee_id': 4, 'tasks_completed': 50, 'hours_worked': 100},
#     {'employee_id': 5, 'tasks_completed': 10, 'hours_worked': 30},
# ]

# for i in employee_list:
#     print(i.values())
        


        
'''add_middle_elems_to_ends_in_even_length_tuple((10, 20, 30, 40)) → (20, 10, 40, 30)
add_middle_elems_to_ends_in_even_length_tuple(("Lenovo", "Dell", "HP", "Asus")) → ("Dell", "Lenovo", "Asus", "HP")'''


# mjn=[10, 20, 30, 40]

# mi=l 
# l=mjn.pop(mi)
# mjn.insert(0,20)
# print(l)
# print(m)

# if len(s)%2==0:
#     mid=len(s)//2
#     print(s[mid-1])
    


            
# strings = [
#     "misunderstanding", "inconsiderately", 
#     "characters", "computers"
# ]           
    
# print(strings)   
# cont=0      
# for i in strings:
#     le=len(i) 
#     if le%3==0 or le%5==0:
#         cont+=1
# print(cont)
        
    
       
# s='alpha'
# print(s.split())

# l=''
# for i in range(len(s)):
#     if i!=1:
#         if i!=len(s)-2:
#             l+=s[i]
        
# print(l)
    
        
# s=["Bulb", "defd", "civic", "Noon", "lol"]


# l=0
# for i in s:
#     if len(i)>=2:
#         if i[0].lower()==i[-1].lower() and i[1].lower()!=i[-2].lower():
#                 l+=1
# print(l)
        
# s=[1,2,3,4,5,6]

# l={}

# for i in s:
#     if i not in l:
#         l[i%3]=i
# print(l)
    
    
# s='kello wold'
# k='why not'
# m=s.split(' ')
# l=m[0]+' '
# if m[0]=='Hello' or m[0]=='Hi':
#     print(True)
# else:
#     print(False)

     
    
# s = 'a b c'
# expected = 'a1b3c'

# k=''

# for i,idx in enumerate(s):
#     if i==' ':
#         k+=str(idx)
#     else:
#         k+=i
# print(k)
        

# key = ['apple', 'banana', 'cherry']
# value = [10, 20, 30, 40]  
# l=-1

# dic={}
# dic[key[l]]=value[l]
# print(dic)

# l = [1, 2, 2, 3, 4, 5, 5, 6, 9]


# s=[]
# even=0
# odd=0
# m={}
# for i in l:
#     if i not in s:
#         s.append(i)

# for j in s:
#     if j%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"'even':{even},'odd':{odd}")

# m['even']=even
# m['odd']=odd

# print(m)



# s='Computer,science,is,amazing'
# count=0
# l=s.split(',')
# print(l)
# vow='aeiou'
# m=[]
# z=[]
# for i in l:
#     count=0
#     for j in i:
#         if j.lower() in vow:
#             count+=1
#     m.append((i,count))
# for wrd,dgt in m:
#     z.append(f'{wrd}({dgt})')
# print(' '.join(z))
    

# s="5x -2= 13"
# a=s.replace('x',' ').replace('=',' ').split()
# if len(a)==3:
#     print(float(int(a[2])-int(a[1]))/int(a[0]))
    
# else:
#     print(float(int(a[-1])/int(a[0])))
    


# print(sum([[1],[2,3],[]]))

# n=2
# s=[2, 3, 5, 7]
# sm=0

# for i in range(len(s)-1,0,-1):
#     sm+=s[(len(s)-1)-i]*n**i
# print(sm+s[-1])
    
    
    
# def is_three_digit_and_digit_sum_divisible_by_k(num:int,k:int):
#     total=0
#     if len(str(num))==3 and num>0:
#         for i in str(num):
#             total+=int(i)
#         if total%k==0:
#             return True
#         else:
#             return False
#     else:
#         return False
    
        
# s=is_three_digit_and_digit_sum_divisible_by_k(807,5)
# print(s)     
        
        
    
# def remove_second_and_second_last(s:str):
#     if len(s)>=4:
#         l=s[0:1]+s[2:-2]+s[-1:]
#         return l
#     else:
#         return ' '
    

        
# print(remove_second_and_second_last('afhb'))   
          


# l=[7,9,11,13,25,27,29]
# b=7
# d={}

# for i in l:
#     if i%b not in d:
#         d[i%b]=i
        
#     else:
#         d[i%b]=i
    
         
# print(d)
# user = {
#     "name": "Ali",
#     "role": "Data Analyst",
#     "skills": ["Python", "SQL", "Power BI"],
# }

# user['name']='Ali'

    
# print(user)
 # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

'''h='hasan'
m='ali'

h=[1,2,3,4,5]

for i in range(len(h)-1,len(h)-1-3,-1):
    h[i]=h[i]**2
print(h)'''
        




# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


'''f="abcdefghijklmnopqrstuvwxyz"    
k="this is not a pangram"
s="the quick brown fox jumps over the lazy dog"

al='abcdefghijklmnopqrstuvwxyz'

l={}
for i in al:
    if i in f:
        if i in l:
            l[i]+=1
        else:
            l[i]=1
    else:
        l[i]=0
    
if l[i]==0:
    print('False')
else:
    print('True')'''
   
  # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    
# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

h='hasan'
m='ali'

# h=[1,2,3,4,5]

# for i in range(len(h)-1,len(h)-1-3,-1):
#     h[i]=h[i]**2
# print(h)
        


'''numbers = [10,21, 20,100, 30, 40, 50]
even=0
odd=0

for i in numbers:
    if i%2==0:
        even+=1
    
    else:
        odd+=1
print(f"Even : {even}\nOdd : {odd}")'''


'''numbers = [1, 2, 3, 2, 4, 1, 5, 3]
n=[]
for i in numbers:
    if i not in n:
        n.append(i)
print(n)'''

# numbers = [1, 2, 3, 2, 4, 1, 5, 3]
# numbers.reverse()
# print(numbers)


'''
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
print(numbers[::-1])




numbers = [1, 2, 3, 2, 4, 1, 5, 3]
s=list(set(numbers))
print(s[-2])
'''

'''
numbers = [0, 1, 0, 3, 12, 0, 5]
l=[]
m=[]
for i in numbers:
    if i==0:
        l.append(i)
    else:
        m.append(i)


m.extend(l)
print(m)
'''


'''a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]


s=[]
for i in a:
    if i in b:
        s.append(i)
print(s)'''


'''
numbers = [1, 2, 2, 3, 3, 3, 4, 4]

n={}
for i in numbers:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)
'''

'''
s = "programming"
vow='aeiouAEIOU'
vow_count=0
cons=0

for i in s:
    if i in vow:
        vow_count+=1
    else:
        cons+=1
print(f"Vowel:{vow_count}\nCons:{cons}")
'''


'''s = "madam"
if s[::]==s[::-1]:
    print(True)
else:
    print(False)'''
    
'''s = "banana"
n={}

for i in s:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)'''

'''s = "programming"
g=[]
for i in s:
    if i not in g:
        g.append(i)
print(''.join(g))'''

# s = "aabbcde"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1


# l=[]
# for i in n:
#     if n.get(i)==1:
#         l.append(i)
# print(l[0])


'''
s = "Python is very powerful language"
m=s.split(' ')
k=[]
for i in m:
    k.append(i)

print(m[i],max(k))
'''




'''
s = "hello python world"
h=s.split(' ')
m=[]
for i in h:
    m.append(i[::-1])
print(' '.join(m))
'''

s = "Python is very powerful languages"
# m=s.split(' ')
# h={}

# for i in m:
#     h[i]=len(i)
# print(h)

# s = "A8B3C2"
# for i in range(0,len(s),2):
#     print(f"{s[i]*int(s[i+1])}",end='')

# '''numbers = [1, 2, 3, 2, 4, 5, 1, 3]
# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
        
# print(n)
        
# s=max(n,key=n.get)
# print(s)'''


     
        
        
 
# s = "mississippi"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# f=max(n,key=n.get)     
# print(f)
    
        
# numbers = [10, 50, 30, 80, 60, 80]
# numbers=set(numbers)
# numbers=list(numbers)
# print(numbers[-2])

# numbers = [10, 15, 20, 25, 30, 35, 40]
# count=0
# for i in numbers:
#     if i%2==1:
#         count+=i
#     else:
#         pass
# print(count)
# s = "programming"
# v='aeiouAEIOU'

# count=0

# for i in s:
#     if i in v:
#         count+=1
# print(count)
        
# numbers = [10, 45, 20, 80, 60, 80]   
# print(numbers)
# numbers=set(numbers)  
# numbers=list(numbers)
# numbers.sort()
# print(numbers[-2])

    
# numbers = [1, 2, 2, 3, 4, 4, 5]
# lst=[]
# for i in numbers:
#     if i not in lst:
#         lst.append(i)
# print(lst)

# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)
        
# d=[]
# for k,v in n.items():
#     if v>1:
#         d.append(k)
# print(d)


# for k,v in n.items():
#     if v>1:
#         print(f"{k}:{v}")

    
# s = "banana"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)


# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]

# c=set(a)
# d=set(b)

# h=c.intersection(d)
# print(list(h))

    
   
# num=153
# n=str(num)
# t=len(n)
# lst=[]
# for i in n:
#     lst.append(int(i)**t)
# print(lst)

# if sum(lst)==num:
#     print('arm num')
# else:
#     print('not a arm number')

# def arm():
#     num_str = input('enter no here: ')
#     num = int(num_str)
#     leng = len(num_str)
    
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == num:
#         print('Hasan')
#     else:
#         print('ali')

# arm()
 

# num = int(input('Enter number: '))

# def arm(n):
#     num_str = str(n)
#     leng = len(num_str)
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == n:
#         print('Hasan')
#     else:
#         print('ali')

# arm(num)



# def armstrong_check(num):
#     number = str(num)
#     len_num = len(number)

#     lst = []
#     for i in number:
#         lst.append(int(i) ** len_num)

#     if sum(lst) == num:
#         return 'yes'
#     else:
#         return 'no'
    
    
# "abcdef" -> "acebdf"
# "12345" -> "13524"

# s='12345' 
# even_lst=[]
# odd_lst=[]
# for i in range(0,len(s)):
#     if i%2==0:
#         even_lst.append(s[i])
#     elif i%2 !=0:
#         odd_lst.append(s[i])
# even_lst.extend(odd_lst)
# final=''.join(even_lst)
# print(final)


# '''>>> keys = ['apple', 'banana', 'cherry']
# >>> values = [10, 20, 30, 40]
# >>> make_dict_from_elems_in_index(keys, values, 1) 
# {'banana': 20}
# >>> make_dict_from_elems_in_index(keys, values, -1) 
# {'cherry': 40}'''

# def dat(data):
#     date=[]
#     suit_value={'S':1,'H':2,'D':3,'C':4}
#     rank_value={'A':1,'J':11,'Q':12,'K':13}
#     suit=data[-1]
#     rank=data[:-1]
#     if suit in suit_value:
#         date.append(int(suit_value[suit]))
#     if rank in rank_value:
#         date.append(int(rank_value[rank]))
#     else:
#         date.append(int(rank))
#     print(tuple((date)))

# dat('7H')
    
'''
>>> rotate_even([1,2,3,4,5,6],1)
[5,2,1,4,3,6]
>>> rotate_even([1,2,3,4,5,6,7,8],3)
[3,2,5,4,7,6,1,8]
'''

# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)


# s=rotate_even([1,2,3,4,5,6],1)
# print(s)

# s=[1,2,3,4,5,6]
# even=s[0::2]
# print(even)

# lst=[1,2,3,4,5,6,7]  
# even=[]
# for i in lst:
#     even.append(str(i))
#     print(type(i))
# print(even)   
    
# st=''.join(even)
# print(st)
    



# s='''
# 2
# Hello World
# Good Night'''
# vow='aeiouAEIOU'
# f=s.strip()
# for i in f:
#     if i not in vow:
#         z=f.replace(i,'#')
# print(z)
    

# s='hasan'
# for i in s:
#     if i=='a':
#         k=s.replace(i,'M')
# print(k)
       



# import random

# def guess_number():
#     num=int(input('enter Your number: '))
#     no=random.randint(1,5)
    
#     if num==no:
#         print('Congratulations You Guess Number')
#     else:
#         print('Retry')
#         print(f"Number was {no}")


# guess_number()




# '''
# >>> rotate_even([1,2,3,4,5,6],1)
# [5,2,1,4,3,6]
# >>> rotate_even([1,2,3,4,5,6,7,8],3)
# [3,2,5,4,7,6,1,8]
# '''


# def rotate_odd(lst:list,k:int):
#     odd_list=lst[1::2]
#     if lst:
#         k=k%len(odd_list)
#         rotate_list=odd_list[-k:]+odd_list[:-k]
#         lst[1::2]=rotate_list
#         return lst
#     else:
#         return 'Empty list'


# l=[1,2,3,4,5,6,7]
# s=rotate_odd(l,5)
# print(s)


# k=4
# s=[1,2,3,4,5,6,7]
# sum=[]

# for i in range(len(s)):
#     for j in range(i+1,len(s)):
#         if not i==j:
#             if s[i]+s[j]==8:
#                 sum.append((i,j))
# print(tuple(sum))


# s=input('''
#     1
#     hello from me
#     welcome
     
#     ''')
# vw='aeiouAEIOU'
# l=s.strip()
# for i in s:
#     if i not in vw:
#         s=s.replace(i,'#')
# print(s)



# def rotate_even(lst,k):
#     even=lst[0::2]
#     if even:
#         k=k%len(even)
#         rotate_even=even[-k:]+even[:-k]
#         result=list(lst)
#         result[0::2]=rotate_even
#         return result
#     else:
#         return list(lst)
        
# l=[1,2,3,4,5,6]       

# s=rotate_even(l,2)
# print(s)

 



# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)

# num=[3,1,2]
# print(num)
# print(sorted(num))
# print(num.sort())
 

# two='''2
# Python Programming
# Data Science''' 

# sp=two.split('\n')
# print(sp)
# vow='aeiouAEIOU'
# l=[]
# for i in sp[1:]:
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#                 l.append(j)
# print(''.join(l))
            
            
    
# two = '''2
# Python Programming
# Data Science'''

# sp = two.split('\n')
# vow = 'aeiou'

# for i in sp[1:]:
#     l = []  
    
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#             l.append(j)
    
#     print(''.join(l))
        

    
# def rv(n:str):
#     l=''
#     line=n.split('\n')
#     s=len(line)-2
#     for i in line[1:]:
#         for j in i[::-1]:
#             l+=j 
       
#     return l

# s=rv(two)
# print(s)
 

# result = -2 ** 2 + 5 // 2 * 3

# print(result)

# result = 3 + 2 > 7 - 4 and not 3 == 7
# print(result)

# Armstrong number checker: Check whether the input number is an Armstrong number (sum of its own digits each raised to the power of the number of digits equals the number itself).
# Name: armstrong_check
# Inputs: number:int
# Output: "yes" if it's an Armstrong number, "no" otherwise.



# def armstrong_check():
#     user_num=int(input())
#     str_num=str(user_num)
#     len_num=len(str_num)
#     lum=[]
#     for i in str_num:
#         lum.append(int(i)**len_num)
#     if sum(lum)==user_num:
#         return True
#     else:
#         return False
    
# f=armstrong_check()
# print(f)  
        

# def factorial(n:int):
#     total=1
#     for i in range(n):
#         total*=n-i
#     return total
    

# s=factorial(5)
# print(s)

# Vowel counter: Count the number of vowels in a string.
# Name: vowel_count
# Inputs: text:str
# Output: the count of vowels (as an integer).


# str_n=input()
# vow='aeiou'
# count=0
# for i in str_n:
#     if i.lower() in vow:
#         count+=1
# print(count)
        

# p=[3,6,9]
# q=p
# r=p.copy()
# s=p[:]

# q.append(12)
# r.insert(0,0)
# p.remove(6)

# print(p,q,r,s)

# >>> format_as_second_comma_first(('hello', 'python'))
# 'python, hello'
# >>> format_as_second_comma_first((1, 2))
# '2, 1'

# >>> rotate_list([1, 2, 3, 4, 5], 2)
# [4, 5, 1, 2, 3]

# s=[1, 2, 3, 4, 5]
# k=5
# # k=k%len(s) 

# t=s[-k:]+s[:-k]
# print(t)

# k=(1, 2, 3, 4, 5, 6)
# (2, 1, 4, 3, 6, 5)

# s=list(k)

# for i in range(0,len(s),2):
#     s[i],s[i+1]=s[i+1],s[i]
# print(tuple(s))
     
# s=([1, 2, 3], [3, 4, 5])
# {1, 2, 4, 5}

# l1=[1, 2, 3]
# l2=[3, 4, 5]

# result = set(l1) ^ set(l2)
# print(result)


# s1='aapple'
# s2='balal'
# l=[]

# for i in s1:
#     if i in s2:
#         if i not in l:
#             l.append(i)
# print(''.join(sorted(l)))

# s='''2
# Hello World
# Good Night'''

# l=[]

# for i in s.split('\n')[1:]:
#     l.clear()
#     for j in i:
#         if j.isalpha() and j.lower() not in 'aeiou':
#             l.append('#')
#         else:
#             l.append(j)
#     print(''.join(l))
    

# x=1
# def f():
#     x+=1
#     print(x)
# f()

# a = [1, 2, 3]
# b = [1, 2, 3]
# c = a

# print(a == b) 
# print(a is b)  
# print(c)

# result = None
# if result is None:
#     print("No value")

# def pat(n:int):
# #     for i in range(n,-1,-1):
# #         if i>0:
# #             print((n-i)*' '+"\\"+(i+i-1)*' '+'/')
# #         elif i==0:
# #             print((n-i)*' '+"X")
#     for i in range(1,n+1):
#         print((n-i)*' '+"/"+(i+i-1)*' '+'\\')
      
# pat(3)

# a=3
# b=4
# c=5

# if a<=b<=c and (a%2==0 or b%2==0):
#     if a**2+b**2==c**2:
#         print(True)
#     else:
#         print('not right')


        
# s='Hasankhant'

# for i in s[len(s)//2:]:
#     if i in 'Aa':
#         print(True)
   
# l='1a2h3j4k58'   
# even=l[0::2]
# odd=l[1::2]

# if even.isdigit() and odd.isalpha():
#     print(True)
# else:
#     print(False)


# s = "whenwhat"
# sec=s[len(s)//2:]
# k='Aa'

# if len(s)%2==0:
#     if 'a' in sec.lower():
#         print(True)
#     else: 
#         print(False)
    
                   
# passage = '''
# word1 Word2 word3 word4 text1 text2
# text3 Text4 word5 text5 word6
# python1 python2 Python3
# '''

# s=passage.split()
# print(s)

# f = [1, 2, 3, 4, 5, 6]

# if len(f)>3:
#     print(f[3:])
# else:
#     print(f.clear())

# with open('hsn.txt','r') as hsn:
#     hsn.write('hello from me \n')
#     hsn.writelines('i am from here')
#     hsn.write('you are good\n')
#     hsn.write('hi you are good')
    
# cont=hsn.read()
# print(cont)
  

# f="abcdefghijklmnopqrstuvwxyz"    
# k="this is not a pangram"
# s="the quick brown fox jumps over the lazy dog"

# al='abcdefghijklmnopqrstuvwxyz'

# l={}
# for i in al:
#     if i in f:
#         if i in l:
#             l[i]+=1
#         else:
#             l[i]=1
#     else:
#         l[i]=0
    
# if l[i]==0:
#     print('False')
# else:
#     print('True')
        
  
# books_data = [
#     ("978-3-16-148410-0", 150, "English", "Thriller"),
#     ("978-0-14-103620-2", 450, "Tamil", "Fantasy"),
#     ("978-1-4028-9467-2", 200, "English", "Fiction"),
#     ("978-0-393-04002-2", 350, "Hindi", "History"),
#     ("978-0-06-112008-4", 300, "English", "Fiction"),
#     ("978-1-60413-970-0", 175, "Bengali", "Mystery"),
#     ("978-0-7432-7356-5", 420, "English", "Science Fiction"),
#     ("978-1-56619-909-4", 100, "Tamil", "Romance"),
#     ("978-1-4088-4994-7", 270, "Telugu", "Biography"),
#     ("978-0-374-53243-2", 540, "English", "Thriller")
#     ]

# for i in books_data[0:2]:
#     if i[1]<200:
#         print(i)
    


# h= ("978-3-16-148410-0", 150, "English", "Thriller")

# for i in h:
#     print(i)


# s=['a','b','c','d','e','f','g','h']
# z=3
# idx=0

# while idx<len(s):
#     for i in range(z-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1
#     for i in range(z-1,0,-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1

# s="A man, a plan, a canal, Panama!"
# l=''
# for i in s:
#     if i.isalpha():
#         l+=i.lower()
# print(l)



# k=passage.splitlines()
# print(k)
# l=''.join(k)
# f=l.split(' ')

# dic={}

# for i in f:
#     if i[0] in dic:
#         dic[i[0]]+=1
#     else:
#         dic[i[0]]=1
# print(dic)

 

# employee_list = [
#    
#     {'employee_id': 2, 'tasks_completed': 60, 'hours_worked': 90},
#     {'employee_id': 3, 'tasks_completed': 60, 'hours_worked': 100},
#     {'employee_id': 4, 'tasks_completed': 50, 'hours_worked': 100},
#     {'employee_id': 5, 'tasks_completed': 10, 'hours_worked': 30},
# ]

# for i in employee_list:
#     print(i.values())
        


        
'''add_middle_elems_to_ends_in_even_length_tuple((10, 20, 30, 40)) → (20, 10, 40, 30)
add_middle_elems_to_ends_in_even_length_tuple(("Lenovo", "Dell", "HP", "Asus")) → ("Dell", "Lenovo", "Asus", "HP")'''


# mjn=[10, 20, 30, 40]

# mi=l 
# l=mjn.pop(mi)
# mjn.insert(0,20)
# print(l)
# print(m)

# if len(s)%2==0:
#     mid=len(s)//2
#     print(s[mid-1])
    


            
# strings = [
#     "misunderstanding", "inconsiderately", 
#     "characters", "computers"
# ]           
    
# print(strings)   
# cont=0      
# for i in strings:
#     le=len(i) 
#     if le%3==0 or le%5==0:
#         cont+=1
# print(cont)
        
    
       
# s='alpha'
# print(s.split())

# l=''
# for i in range(len(s)):
#     if i!=1:
#         if i!=len(s)-2:
#             l+=s[i]
        
# print(l)
    
        
# s=["Bulb", "defd", "civic", "Noon", "lol"]


# l=0
# for i in s:
#     if len(i)>=2:
#         if i[0].lower()==i[-1].lower() and i[1].lower()!=i[-2].lower():
#                 l+=1
# print(l)
        
# s=[1,2,3,4,5,6]

# l={}

# for i in s:
#     if i not in l:
#         l[i%3]=i
# print(l)
    
    
# s='kello wold'
# k='why not'
# m=s.split(' ')
# l=m[0]+' '
# if m[0]=='Hello' or m[0]=='Hi':
#     print(True)
# else:
#     print(False)

     
    
# s = 'a b c'
# expected = 'a1b3c'

# k=''

# for i,idx in enumerate(s):
#     if i==' ':
#         k+=str(idx)
#     else:
#         k+=i
# print(k)
        

# key = ['apple', 'banana', 'cherry']
# value = [10, 20, 30, 40]  
# l=-1

# dic={}
# dic[key[l]]=value[l]
# print(dic)

# l = [1, 2, 2, 3, 4, 5, 5, 6, 9]


# s=[]
# even=0
# odd=0
# m={}
# for i in l:
#     if i not in s:
#         s.append(i)

# for j in s:
#     if j%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"'even':{even},'odd':{odd}")

# m['even']=even
# m['odd']=odd

# print(m)



# s='Computer,science,is,amazing'
# count=0
# l=s.split(',')
# print(l)
# vow='aeiou'
# m=[]
# z=[]
# for i in l:
#     count=0
#     for j in i:
#         if j.lower() in vow:
#             count+=1
#     m.append((i,count))
# for wrd,dgt in m:
#     z.append(f'{wrd}({dgt})')
# print(' '.join(z))
    

# s="5x -2= 13"
# a=s.replace('x',' ').replace('=',' ').split()
# if len(a)==3:
#     print(float(int(a[2])-int(a[1]))/int(a[0]))
    
# else:
#     print(float(int(a[-1])/int(a[0])))
    


# print(sum([[1],[2,3],[]]))

# n=2
# s=[2, 3, 5, 7]
# sm=0

# for i in range(len(s)-1,0,-1):
#     sm+=s[(len(s)-1)-i]*n**i
# print(sm+s[-1])
    
    
    
# def is_three_digit_and_digit_sum_divisible_by_k(num:int,k:int):
#     total=0
#     if len(str(num))==3 and num>0:
#         for i in str(num):
#             total+=int(i)
#         if total%k==0:
#             return True
#         else:
#             return False
#     else:
#         return False
    
        
# s=is_three_digit_and_digit_sum_divisible_by_k(807,5)
# print(s)     
        
        
    
# def remove_second_and_second_last(s:str):
#     if len(s)>=4:
#         l=s[0:1]+s[2:-2]+s[-1:]
#         return l
#     else:
#         return ' '
    

        
# print(remove_second_and_second_last('afhb'))   
          


# l=[7,9,11,13,25,27,29]
# b=7
# d={}

# for i in l:
#     if i%b not in d:
#         d[i%b]=i
        
#     else:
#         d[i%b]=i
    
         
# print(d)
# user = {
#     "name": "Ali",
#     "role": "Data Analyst",
#     "skills": ["Python", "SQL", "Power BI"],
# }

# user['name']='Ali'

    
# print(user)
 # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

'''h='hasan'
m='ali'

h=[1,2,3,4,5]

for i in range(len(h)-1,len(h)-1-3,-1):
    h[i]=h[i]**2
print(h)'''
        




# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


'''f="abcdefghijklmnopqrstuvwxyz"    
k="this is not a pangram"
s="the quick brown fox jumps over the lazy dog"

al='abcdefghijklmnopqrstuvwxyz'

l={}
for i in al:
    if i in f:
        if i in l:
            l[i]+=1
        else:
            l[i]=1
    else:
        l[i]=0
    
if l[i]==0:
    print('False')
else:
    print('True')'''
   
  # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    
# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

h='hasan'
m='ali'

# h=[1,2,3,4,5]

# for i in range(len(h)-1,len(h)-1-3,-1):
#     h[i]=h[i]**2
# print(h)
        


'''numbers = [10,21, 20,100, 30, 40, 50]
even=0
odd=0

for i in numbers:
    if i%2==0:
        even+=1
    
    else:
        odd+=1
print(f"Even : {even}\nOdd : {odd}")'''


'''numbers = [1, 2, 3, 2, 4, 1, 5, 3]
n=[]
for i in numbers:
    if i not in n:
        n.append(i)
print(n)'''

# numbers = [1, 2, 3, 2, 4, 1, 5, 3]
# numbers.reverse()
# print(numbers)


'''
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
print(numbers[::-1])




numbers = [1, 2, 3, 2, 4, 1, 5, 3]
s=list(set(numbers))
print(s[-2])
'''

'''
numbers = [0, 1, 0, 3, 12, 0, 5]
l=[]
m=[]
for i in numbers:
    if i==0:
        l.append(i)
    else:
        m.append(i)


m.extend(l)
print(m)
'''


'''a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]


s=[]
for i in a:
    if i in b:
        s.append(i)
print(s)'''


'''
numbers = [1, 2, 2, 3, 3, 3, 4, 4]

n={}
for i in numbers:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)
'''

'''
s = "programming"
vow='aeiouAEIOU'
vow_count=0
cons=0

for i in s:
    if i in vow:
        vow_count+=1
    else:
        cons+=1
print(f"Vowel:{vow_count}\nCons:{cons}")
'''


'''s = "madam"
if s[::]==s[::-1]:
    print(True)
else:
    print(False)'''
    
'''s = "banana"
n={}

for i in s:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)'''

'''s = "programming"
g=[]
for i in s:
    if i not in g:
        g.append(i)
print(''.join(g))'''

# s = "aabbcde"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1


# l=[]
# for i in n:
#     if n.get(i)==1:
#         l.append(i)
# print(l[0])


'''
s = "Python is very powerful language"
m=s.split(' ')
k=[]
for i in m:
    k.append(i)

print(m[i],max(k))
'''




'''
s = "hello python world"
h=s.split(' ')
m=[]
for i in h:
    m.append(i[::-1])
print(' '.join(m))
'''

s = "Python is very powerful languages"
# m=s.split(' ')
# h={}

# for i in m:
#     h[i]=len(i)
# print(h)

# s = "A8B3C2"
# for i in range(0,len(s),2):
#     print(f"{s[i]*int(s[i+1])}",end='')

# '''numbers = [1, 2, 3, 2, 4, 5, 1, 3]
# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
        
# print(n)
        
# s=max(n,key=n.get)
# print(s)'''


     
        
        
 
# s = "mississippi"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# f=max(n,key=n.get)     
# print(f)
    
        
# numbers = [10, 50, 30, 80, 60, 80]
# numbers=set(numbers)
# numbers=list(numbers)
# print(numbers[-2])

# numbers = [10, 15, 20, 25, 30, 35, 40]
# count=0
# for i in numbers:
#     if i%2==1:
#         count+=i
#     else:
#         pass
# print(count)
# s = "programming"
# v='aeiouAEIOU'

# count=0

# for i in s:
#     if i in v:
#         count+=1
# print(count)
        
# numbers = [10, 45, 20, 80, 60, 80]   
# print(numbers)
# numbers=set(numbers)  
# numbers=list(numbers)
# numbers.sort()
# print(numbers[-2])

    
# numbers = [1, 2, 2, 3, 4, 4, 5]
# lst=[]
# for i in numbers:
#     if i not in lst:
#         lst.append(i)
# print(lst)

# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)
        
# d=[]
# for k,v in n.items():
#     if v>1:
#         d.append(k)
# print(d)


# for k,v in n.items():
#     if v>1:
#         print(f"{k}:{v}")

    
# s = "banana"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)


# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]

# c=set(a)
# d=set(b)

# h=c.intersection(d)
# print(list(h))

    
   
# num=153
# n=str(num)
# t=len(n)
# lst=[]
# for i in n:
#     lst.append(int(i)**t)
# print(lst)

# if sum(lst)==num:
#     print('arm num')
# else:
#     print('not a arm number')

# def arm():
#     num_str = input('enter no here: ')
#     num = int(num_str)
#     leng = len(num_str)
    
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == num:
#         print('Hasan')
#     else:
#         print('ali')

# arm()
 

# num = int(input('Enter number: '))

# def arm(n):
#     num_str = str(n)
#     leng = len(num_str)
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == n:
#         print('Hasan')
#     else:
#         print('ali')

# arm(num)



# def armstrong_check(num):
#     number = str(num)
#     len_num = len(number)

#     lst = []
#     for i in number:
#         lst.append(int(i) ** len_num)

#     if sum(lst) == num:
#         return 'yes'
#     else:
#         return 'no'
    
    
# "abcdef" -> "acebdf"
# "12345" -> "13524"

# s='12345' 
# even_lst=[]
# odd_lst=[]
# for i in range(0,len(s)):
#     if i%2==0:
#         even_lst.append(s[i])
#     elif i%2 !=0:
#         odd_lst.append(s[i])
# even_lst.extend(odd_lst)
# final=''.join(even_lst)
# print(final)


# '''>>> keys = ['apple', 'banana', 'cherry']
# >>> values = [10, 20, 30, 40]
# >>> make_dict_from_elems_in_index(keys, values, 1) 
# {'banana': 20}
# >>> make_dict_from_elems_in_index(keys, values, -1) 
# {'cherry': 40}'''

# def dat(data):
#     date=[]
#     suit_value={'S':1,'H':2,'D':3,'C':4}
#     rank_value={'A':1,'J':11,'Q':12,'K':13}
#     suit=data[-1]
#     rank=data[:-1]
#     if suit in suit_value:
#         date.append(int(suit_value[suit]))
#     if rank in rank_value:
#         date.append(int(rank_value[rank]))
#     else:
#         date.append(int(rank))
#     print(tuple((date)))

# dat('7H')
    
'''
>>> rotate_even([1,2,3,4,5,6],1)
[5,2,1,4,3,6]
>>> rotate_even([1,2,3,4,5,6,7,8],3)
[3,2,5,4,7,6,1,8]
'''

# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)


# s=rotate_even([1,2,3,4,5,6],1)
# print(s)

# s=[1,2,3,4,5,6]
# even=s[0::2]
# print(even)

# lst=[1,2,3,4,5,6,7]  
# even=[]
# for i in lst:
#     even.append(str(i))
#     print(type(i))
# print(even)   
    
# st=''.join(even)
# print(st)
    



# s='''
# 2
# Hello World
# Good Night'''
# vow='aeiouAEIOU'
# f=s.strip()
# for i in f:
#     if i not in vow:
#         z=f.replace(i,'#')
# print(z)
    

# s='hasan'
# for i in s:
#     if i=='a':
#         k=s.replace(i,'M')
# print(k)
       



# import random

# def guess_number():
#     num=int(input('enter Your number: '))
#     no=random.randint(1,5)
    
#     if num==no:
#         print('Congratulations You Guess Number')
#     else:
#         print('Retry')
#         print(f"Number was {no}")


# guess_number()




# '''
# >>> rotate_even([1,2,3,4,5,6],1)
# [5,2,1,4,3,6]
# >>> rotate_even([1,2,3,4,5,6,7,8],3)
# [3,2,5,4,7,6,1,8]
# '''


# def rotate_odd(lst:list,k:int):
#     odd_list=lst[1::2]
#     if lst:
#         k=k%len(odd_list)
#         rotate_list=odd_list[-k:]+odd_list[:-k]
#         lst[1::2]=rotate_list
#         return lst
#     else:
#         return 'Empty list'


# l=[1,2,3,4,5,6,7]
# s=rotate_odd(l,5)
# print(s)


# k=4
# s=[1,2,3,4,5,6,7]
# sum=[]

# for i in range(len(s)):
#     for j in range(i+1,len(s)):
#         if not i==j:
#             if s[i]+s[j]==8:
#                 sum.append((i,j))
# print(tuple(sum))


# s=input('''
#     1
#     hello from me
#     welcome
     
#     ''')
# vw='aeiouAEIOU'
# l=s.strip()
# for i in s:
#     if i not in vw:
#         s=s.replace(i,'#')
# print(s)



# def rotate_even(lst,k):
#     even=lst[0::2]
#     if even:
#         k=k%len(even)
#         rotate_even=even[-k:]+even[:-k]
#         result=list(lst)
#         result[0::2]=rotate_even
#         return result
#     else:
#         return list(lst)
        
# l=[1,2,3,4,5,6]       

# s=rotate_even(l,2)
# print(s)

 



# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)

# num=[3,1,2]
# print(num)
# print(sorted(num))
# print(num.sort())
 

# two='''2
# Python Programming
# Data Science''' 

# sp=two.split('\n')
# print(sp)
# vow='aeiouAEIOU'
# l=[]
# for i in sp[1:]:
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#                 l.append(j)
# print(''.join(l))
            
            
    
# two = '''2
# Python Programming
# Data Science'''

# sp = two.split('\n')
# vow = 'aeiou'

# for i in sp[1:]:
#     l = []  
    
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#             l.append(j)
    
#     print(''.join(l))
        

    
# def rv(n:str):
#     l=''
#     line=n.split('\n')
#     s=len(line)-2
#     for i in line[1:]:
#         for j in i[::-1]:
#             l+=j 
       
#     return l

# s=rv(two)
# print(s)
 

# result = -2 ** 2 + 5 // 2 * 3

# print(result)

# result = 3 + 2 > 7 - 4 and not 3 == 7
# print(result)

# Armstrong number checker: Check whether the input number is an Armstrong number (sum of its own digits each raised to the power of the number of digits equals the number itself).
# Name: armstrong_check
# Inputs: number:int
# Output: "yes" if it's an Armstrong number, "no" otherwise.



# def armstrong_check():
#     user_num=int(input())
#     str_num=str(user_num)
#     len_num=len(str_num)
#     lum=[]
#     for i in str_num:
#         lum.append(int(i)**len_num)
#     if sum(lum)==user_num:
#         return True
#     else:
#         return False
    
# f=armstrong_check()
# print(f)  
        

# def factorial(n:int):
#     total=1
#     for i in range(n):
#         total*=n-i
#     return total
    

# s=factorial(5)
# print(s)

# Vowel counter: Count the number of vowels in a string.
# Name: vowel_count
# Inputs: text:str
# Output: the count of vowels (as an integer).


# str_n=input()
# vow='aeiou'
# count=0
# for i in str_n:
#     if i.lower() in vow:
#         count+=1
# print(count)
        

# p=[3,6,9]
# q=p
# r=p.copy()
# s=p[:]

# q.append(12)
# r.insert(0,0)
# p.remove(6)

# print(p,q,r,s)

# >>> format_as_second_comma_first(('hello', 'python'))
# 'python, hello'
# >>> format_as_second_comma_first((1, 2))
# '2, 1'

# >>> rotate_list([1, 2, 3, 4, 5], 2)
# [4, 5, 1, 2, 3]

# s=[1, 2, 3, 4, 5]
# k=5
# # k=k%len(s) 

# t=s[-k:]+s[:-k]
# print(t)

# k=(1, 2, 3, 4, 5, 6)
# (2, 1, 4, 3, 6, 5)

# s=list(k)

# for i in range(0,len(s),2):
#     s[i],s[i+1]=s[i+1],s[i]
# print(tuple(s))
     
# s=([1, 2, 3], [3, 4, 5])
# {1, 2, 4, 5}

# l1=[1, 2, 3]
# l2=[3, 4, 5]

# result = set(l1) ^ set(l2)
# print(result)


# s1='aapple'
# s2='balal'
# l=[]

# for i in s1:
#     if i in s2:
#         if i not in l:
#             l.append(i)
# print(''.join(sorted(l)))

# s='''2
# Hello World
# Good Night'''

# l=[]

# for i in s.split('\n')[1:]:
#     l.clear()
#     for j in i:
#         if j.isalpha() and j.lower() not in 'aeiou':
#             l.append('#')
#         else:
#             l.append(j)
#     print(''.join(l))
    

# x=1
# def f():
#     x+=1
#     print(x)
# f()

# a = [1, 2, 3]
# b = [1, 2, 3]
# c = a

# print(a == b) 
# print(a is b)  
# print(c)

# result = None
# if result is None:
#     print("No value")

# def pat(n:int):
# #     for i in range(n,-1,-1):
# #         if i>0:
# #             print((n-i)*' '+"\\"+(i+i-1)*' '+'/')
# #         elif i==0:
# #             print((n-i)*' '+"X")
#     for i in range(1,n+1):
#         print((n-i)*' '+"/"+(i+i-1)*' '+'\\')
      
# pat(3)

# a=3
# b=4
# c=5

# if a<=b<=c and (a%2==0 or b%2==0):
#     if a**2+b**2==c**2:
#         print(True)
#     else:
#         print('not right')


        
# s='Hasankhant'

# for i in s[len(s)//2:]:
#     if i in 'Aa':
#         print(True)
   
# l='1a2h3j4k58'   
# even=l[0::2]
# odd=l[1::2]

# if even.isdigit() and odd.isalpha():
#     print(True)
# else:
#     print(False)


# s = "whenwhat"
# sec=s[len(s)//2:]
# k='Aa'

# if len(s)%2==0:
#     if 'a' in sec.lower():
#         print(True)
#     else: 
#         print(False)
    
                   
# passage = '''
# word1 Word2 word3 word4 text1 text2
# text3 Text4 word5 text5 word6
# python1 python2 Python3
# '''

# s=passage.split()
# print(s)

# f = [1, 2, 3, 4, 5, 6]

# if len(f)>3:
#     print(f[3:])
# else:
#     print(f.clear())

# with open('hsn.txt','r') as hsn:
#     hsn.write('hello from me \n')
#     hsn.writelines('i am from here')
#     hsn.write('you are good\n')
#     hsn.write('hi you are good')
    
# cont=hsn.read()
# print(cont)
  

# f="abcdefghijklmnopqrstuvwxyz"    
# k="this is not a pangram"
# s="the quick brown fox jumps over the lazy dog"

# al='abcdefghijklmnopqrstuvwxyz'

# l={}
# for i in al:
#     if i in f:
#         if i in l:
#             l[i]+=1
#         else:
#             l[i]=1
#     else:
#         l[i]=0
    
# if l[i]==0:
#     print('False')
# else:
#     print('True')
        
  
# books_data = [
#     ("978-3-16-148410-0", 150, "English", "Thriller"),
#     ("978-0-14-103620-2", 450, "Tamil", "Fantasy"),
#     ("978-1-4028-9467-2", 200, "English", "Fiction"),
#     ("978-0-393-04002-2", 350, "Hindi", "History"),
#     ("978-0-06-112008-4", 300, "English", "Fiction"),
#     ("978-1-60413-970-0", 175, "Bengali", "Mystery"),
#     ("978-0-7432-7356-5", 420, "English", "Science Fiction"),
#     ("978-1-56619-909-4", 100, "Tamil", "Romance"),
#     ("978-1-4088-4994-7", 270, "Telugu", "Biography"),
#     ("978-0-374-53243-2", 540, "English", "Thriller")
#     ]

# for i in books_data[0:2]:
#     if i[1]<200:
#         print(i)
    


# h= ("978-3-16-148410-0", 150, "English", "Thriller")

# for i in h:
#     print(i)


# s=['a','b','c','d','e','f','g','h']
# z=3
# idx=0

# while idx<len(s):
#     for i in range(z-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1
#     for i in range(z-1,0,-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1

# s="A man, a plan, a canal, Panama!"
# l=''
# for i in s:
#     if i.isalpha():
#         l+=i.lower()
# print(l)



# k=passage.splitlines()
# print(k)
# l=''.join(k)
# f=l.split(' ')

# dic={}

# for i in f:
#     if i[0] in dic:
#         dic[i[0]]+=1
#     else:
#         dic[i[0]]=1
# print(dic)

 

# employee_list = [
#    
#     {'employee_id': 2, 'tasks_completed': 60, 'hours_worked': 90},
#     {'employee_id': 3, 'tasks_completed': 60, 'hours_worked': 100},
#     {'employee_id': 4, 'tasks_completed': 50, 'hours_worked': 100},
#     {'employee_id': 5, 'tasks_completed': 10, 'hours_worked': 30},
# ]

# for i in employee_list:
#     print(i.values())
        


        
'''add_middle_elems_to_ends_in_even_length_tuple((10, 20, 30, 40)) → (20, 10, 40, 30)
add_middle_elems_to_ends_in_even_length_tuple(("Lenovo", "Dell", "HP", "Asus")) → ("Dell", "Lenovo", "Asus", "HP")'''


# mjn=[10, 20, 30, 40]

# mi=l 
# l=mjn.pop(mi)
# mjn.insert(0,20)
# print(l)
# print(m)

# if len(s)%2==0:
#     mid=len(s)//2
#     print(s[mid-1])
    


            
# strings = [
#     "misunderstanding", "inconsiderately", 
#     "characters", "computers"
# ]           
    
# print(strings)   
# cont=0      
# for i in strings:
#     le=len(i) 
#     if le%3==0 or le%5==0:
#         cont+=1
# print(cont)
        
    
       
# s='alpha'
# print(s.split())

# l=''
# for i in range(len(s)):
#     if i!=1:
#         if i!=len(s)-2:
#             l+=s[i]
        
# print(l)
    
        
# s=["Bulb", "defd", "civic", "Noon", "lol"]


# l=0
# for i in s:
#     if len(i)>=2:
#         if i[0].lower()==i[-1].lower() and i[1].lower()!=i[-2].lower():
#                 l+=1
# print(l)
        
# s=[1,2,3,4,5,6]

# l={}

# for i in s:
#     if i not in l:
#         l[i%3]=i
# print(l)
    
    
# s='kello wold'
# k='why not'
# m=s.split(' ')
# l=m[0]+' '
# if m[0]=='Hello' or m[0]=='Hi':
#     print(True)
# else:
#     print(False)

     
    
# s = 'a b c'
# expected = 'a1b3c'

# k=''

# for i,idx in enumerate(s):
#     if i==' ':
#         k+=str(idx)
#     else:
#         k+=i
# print(k)
        

# key = ['apple', 'banana', 'cherry']
# value = [10, 20, 30, 40]  
# l=-1

# dic={}
# dic[key[l]]=value[l]
# print(dic)

# l = [1, 2, 2, 3, 4, 5, 5, 6, 9]


# s=[]
# even=0
# odd=0
# m={}
# for i in l:
#     if i not in s:
#         s.append(i)

# for j in s:
#     if j%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"'even':{even},'odd':{odd}")

# m['even']=even
# m['odd']=odd

# print(m)



# s='Computer,science,is,amazing'
# count=0
# l=s.split(',')
# print(l)
# vow='aeiou'
# m=[]
# z=[]
# for i in l:
#     count=0
#     for j in i:
#         if j.lower() in vow:
#             count+=1
#     m.append((i,count))
# for wrd,dgt in m:
#     z.append(f'{wrd}({dgt})')
# print(' '.join(z))
    

# s="5x -2= 13"
# a=s.replace('x',' ').replace('=',' ').split()
# if len(a)==3:
#     print(float(int(a[2])-int(a[1]))/int(a[0]))
    
# else:
#     print(float(int(a[-1])/int(a[0])))
    


# print(sum([[1],[2,3],[]]))

# n=2
# s=[2, 3, 5, 7]
# sm=0

# for i in range(len(s)-1,0,-1):
#     sm+=s[(len(s)-1)-i]*n**i
# print(sm+s[-1])
    
    
    
# def is_three_digit_and_digit_sum_divisible_by_k(num:int,k:int):
#     total=0
#     if len(str(num))==3 and num>0:
#         for i in str(num):
#             total+=int(i)
#         if total%k==0:
#             return True
#         else:
#             return False
#     else:
#         return False
    
        
# s=is_three_digit_and_digit_sum_divisible_by_k(807,5)
# print(s)     
        
        
    
# def remove_second_and_second_last(s:str):
#     if len(s)>=4:
#         l=s[0:1]+s[2:-2]+s[-1:]
#         return l
#     else:
#         return ' '
    

        
# print(remove_second_and_second_last('afhb'))   
          


# l=[7,9,11,13,25,27,29]
# b=7
# d={}

# for i in l:
#     if i%b not in d:
#         d[i%b]=i
        
#     else:
#         d[i%b]=i
    
         
# print(d)
# user = {
#     "name": "Ali",
#     "role": "Data Analyst",
#     "skills": ["Python", "SQL", "Power BI"],
# }

# user['name']='Ali'

    
# print(user)
 # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

'''h='hasan'
m='ali'

h=[1,2,3,4,5]

for i in range(len(h)-1,len(h)-1-3,-1):
    h[i]=h[i]**2
print(h)'''
        




# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


'''f="abcdefghijklmnopqrstuvwxyz"    
k="this is not a pangram"
s="the quick brown fox jumps over the lazy dog"

al='abcdefghijklmnopqrstuvwxyz'

l={}
for i in al:
    if i in f:
        if i in l:
            l[i]+=1
        else:
            l[i]=1
    else:
        l[i]=0
    
if l[i]==0:
    print('False')
else:
    print('True')'''
   
  # def check(num1:int,num2:int):
#     if str(num1)[-1]==str(num2)[-1]:
#         return 'same'
#     else:
#         return 'different'
    
# h=check(41,30)
# print(h)

# def cal(n:int,f:int):
#     prts=[]
#     quotent=n//f
#     remender=n%f
#     for i in range(f):
#         if i<remender:
#             prts.append(quotent+1)
#         else:
#             prts.append(quotent)
#     return prts      
                
# h=cal(10,3)  
# print(h)


# s=''' hello this is hasan and tell me abiut your self 
# i hope u are good and most of time good'''
# v='AEIOUaeiou'
# lst=[]
# for i in s:
#     if i in v:
#         lst.append(i)
# print(lst[::-1])


# Problem Statement:
# Aapko ek integers ki list di gayi hai. Aapko list ko Rotate Right (Right Shift) karna hai by k steps.

# Yani list ke aakhri k elements aage aa jayenge aur baki elements piche chale jayenge.

# s=[1,2,3,4,3,4]
# k=2

# lst=s[-k:]+s[:-k]
# print(lst)

# s='hasan'
# m=s[1:-2].upper()+s[:3]+s[:]
# print(s)
# print(m)


# s='this is hasan from something'
# lst=s.split()
# print(lst)#['this', 'is', 'hasan', 'from', 'something']
# app=[]
# for i in lst:
#     i=i[0].upper()+i[1:-1]+i[-1].upper()
#     app.append(i)

# kl=" ".join(app)
# print(kl)


# Aapko ek string di gayi hai.
# Aapko usme se saare Duplicate characters ko remove karna hai aur original order maintain rakhna hai.
# text='programming'
# lst=[]
# for i in text:
#     lst.append(i)
# print(set(lst)) 


# Problem Statement:
# Aapko ek string di gayi hai. Aapko string ke sabse pehle NON-REPEATING (Unique)
# character ka index dhoondhna hai. Agar aisa koi character na ho, toh -1 return karna hai.

# Sample Input: "python 3.9 is fun"
# Expected Output: Vowels = 3, Consonants = 8

# txt='python 3.9 is fun'
# vowel='aeiouAEIOU'
# v=[]
# c=[]
# cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'

# for i in txt:
#     if i in vowel:
#         v.append(i)
#     elif i in cons:
#         c.append(i)
# print(len(v))
# print(len(c))
        
# Question 2: Target Character Ki Index Position Nikalna
# Problem Statement:
# Ek string mein se kisi particular character (e.g., 'a') ki saari index positions ek list mein store karke print kijiye.

# Python
# Sample Input: text = "banana", target = "a"
# Expected Output: [1, 3, 5]

# Ek string me se saare Vowels (a, e, i, o, u) 
# ko remove karke baki string return kijiye. (Case-insensitive check karna hai).

# txt= "Python Programming"
# vow='aeiouAEIOU'
# v=[]
# for i in txt:
#     if i not in vow:
#         v.append(i)
# s=" ".join(v)
# print(s)

# Problem Statement:
# Ek numbers ki list mein Negative numbers ko left side aur Positive numbers ko right side shift kijiye, 
# par unka aapas ka order change nahi hona chahiye (Stable Sorting).
# hsn= [1, -2, 3, -4, -1, 6]

# conntnegative=[]
# countpositive=[]
# for i in hsn:
#     if i<0:
#         conntnegative.append(i)
#     elif i>0:
#         countpositive.append(i)
# # print(countpositive)
# # print(conntnegative)

# print(conntnegative+countpositive)

# Question 13: Loops & Index Tracking
# Problem Statement:
# Ek list mein wo saare elements dhundhiye jo apne Index Number ke barabar hain (i.e., nums[i] == i). 

# hsn= [10, 1, 5, 3, 8, 5]
# h=[]
# for idx,val in enumerate(hsn):
#     if idx==val:
#         h.append(val)
# print(h)
        
# Question 14: Frequency & Counting
# Problem Statement:
# String me kaun-kaun se characters sirf ek hi baar (Unique) aaye hain, unki ek list banayein.
# Sample="swiss"
# lst=list(Sample)
# v=[]
# for i in lst:
#     if i not in v:
#         v.append(i)
# print(v)

# Question 15: Search & Filter Logic
# Problem Statement:
# Ek string list me se unhi words ko filter karke nayi list banao
# jo Vowel se start hote hain AUR unka length even (2, 4, 6...) hai.

# Sample =["apple", "egg", "ice", "orange", "om"]
# vow='aeiouAEIOU'
# V=[]
# for i in Sample:
#     if i[0] in vow and len(i)%2==0:
#         V.append(i)
# print(V)      

# Problem Statement:
# Ek string di gayi hai. Continuous repeating characters ko unke count ke sath compress karke nayi string banayein.

 # Sample Input: s = "aabcccccaaa"
#s = "aabcccccaaa"
# v=[]
# s=[]
# nums = [0, 1, 0, 3, 12]
# for i in nums:
#     if i==0:
#         v.append(i)
#     elif i!=0:
#         s.append(i)
# print(s+v)

# Problem Statement:
# Ek sentence (words ki list ya string) di gayi hai. Unhi words ko filter karke nayi list mein daliye jo Palindrome hain (matlab aage aur piche se same read hote hain, e.g., "madam"), aur unka length 3 se bada hona chahiye.

# Sample Input: words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# words = ["racecar", "noon", "cat", "madam", "kayak", "a"]
# v=[]
# for i in words:
#     if i[:]==i[::-1] and len(i)>3:
#         v.append(i)
# print(v)         

# Problem Statement:
# Ek sentence (string) diya gaya hai. Un sabhi words ko count kijiye jo 
# Vowels (a, e, i, o, u) se start hote hain (Case-insensitive: uppercase aur lowercase dono count hone chahiye).

# sentence = "Apple is delicious and Elephant is huge"
# vow='aeiouAEIOU'
# v=[]
# lst=sentence.split()
# print(lst)
# for i in lst:
#     if i[0] in vow:
#         v.append(i)
# print(v)
# print(len(v))

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# lst=[]
# for i in list1:
#     if i in list2:
#         lst.append(i)
# print(lst)

# Level: Medium-Tricky | Topics: String Slicing + Loop / Join
# Problem Statement:
# Ek sentence diya gaya hai. Sentence ke words ka order same rakhna hai, 
# lekin har individual word ko reverse (ulta) kar dena hai.

# s = "python is fun"
# v=[]
# lst=s.split()
# for i in lst:
#     v.append(i[::-1])
# print(v)

# Write a Python function filter_words(words) that takes a list of strings and returns a new list containing only the words that meet both conditions:
# Starts with a vowel (a, e, i, o, u — case-insensitive)
# Has an even number of characters
     
# words = ["Apple", "orange", "elephant", "ice", "Umbrella", "ink", "Owl"]   

# def cal(words):
#     vow='aeiouAEIOU'
#     v=[]
#     for i in words:
#         if i[0] in vow and len(i)%2==0:
#             v.append(i)
#     return v

# s=cal(words)
# print(s)
    

# Write a Python function find_anagrams(words) that takes a list of strings
# and finds all pairs of words that are anagrams of each other (words made of the exact same letters in a different order).
# Return the pairs as a list of tuples.   
#words = ["cat", "dog", "tac", "god", "act", "python"]

# Problem 1: Multiplication Table Grid (2D Data / Combination)
# Write a Python program that prints a 5x5 multiplication table using nested loops.
# Goal:
# Outer loop holds the Row number (1 to 5).
# Inner loop holds the Column number (1 to 5) and multiplies it with the Row number.

# for i in range(1,6):
#     for j in range(1,6):
#         print(i*j,end=' ') 
#     print()

# Problem 2: Find Common Characters Across Words (Comparing Strings)
# Write a Python function common_chars(word1, word2) that takes two words and
# returns a list of characters that appear in both words.
# Goal:
# Outer loop freezes each character of word1.
# Inner loop cycles through word2 to check if that frozen character exists there.

word1 = "apple"
word2 = "peach"

# def cal(word1:str,word2:str):
#     v=[]
#     for i in word1:
#         if i in word2:
#             if i not in v:
#                 v.append(i)
            
#     print(v)

# cal(word1,word2)      

# for i in range(1,5):
#     print("*"*i)
    
# for i in range(1,5):
#     for j in range(i):
#         print("*",end='')
#     print() 

# for i in range(5,0,-1):
#     print("*"*i)
    
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end='')
#     print()

# Problem 1: The Number Pyramid (Tracking Changing Values)
# Print a number triangle where the number printed matches the current row number.
# Goal: The outer loop controls the row (1 to 5), and the inner loop prints that row's number i times.
# Expected Output (n = 5):

'''
Problem 1: The Number Triangle (Printing Numbers Instead of Stars)
Goal: Build a growing number triangle where each row prints numbers starting from 1 up to the row number i.
💡 Hint: The inner loop needs to count from 1 up to i. What range() gives you numbers starting at 1 and ending at i?
Expected Output (n = 5):
'''
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    

'''Problem 2: Reverse Number Triangle
Numbers decrease as you go down, starting from 5 down to 1.

Expected Output:'''

# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

'''Problem 3: Continuous Number Pyramid (Floyd's Triangle)
A single counter keeps increasing across all rows!

Expected Output:

Plaintext
1
2 3
4 5 6
7 8 9 10'''


# s='hasan'
# vow='aeiouAEIOU'
# even_ind=s[0::2]
# for i in even_ind:
#     if i not in vow:
#         return True
 
# def cal(s:str):
#     vow='aeiouAEIOU'
#     even_ind=s[0::2]
#     for i in even_ind:
#         if i not in vow:
#             return True

# import pyspark
 
# print(pyspark.__version__)
# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("First Spark") \
#     .getOrCreate()

# print("Spark Started!")

# spark.stop()
    
# battery = 95
# while battery < 100:
#     print("Charging... Current:", battery)
#     battery = battery + 2
# print("Fully Charged!")

# def find_indices_of_element(l, elem):
#     """Find all indices of an element in a list.

#     Args:
#         l (list): The input list.
#         elem: The element to find.

#     Returns:
#         list: A list of indices where the element is found.

#     Examples:
#         >>> find_indices_of_element([1, 2, 3, 2, 4], 2)
#         [1, 3]
#         >>> find_indices_of_element(['a', 'b', 'a', 'c'], 'a')
#         [0, 2]
#     """


#l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,3]
# print(l.count(2))
# s=[]
# for e,i in enumerate(l):
#     if i==2:
#         s.append(e)
# print(s)



# l=[1,2,3,4,5,6,6,5,4,7,5,1,2,3,2,1,3,2,9,72] 
# print(len(l)) 
# h=[]
# if len(l)%2==0:
#     for i in range(0,len(l),2):
#         h.extend([l[i+1],l[i]])
#     print(h)

h='hasan'
m='ali'

# h=[1,2,3,4,5]

# for i in range(len(h)-1,len(h)-1-3,-1):
#     h[i]=h[i]**2
# print(h)
        


'''numbers = [10,21, 20,100, 30, 40, 50]
even=0
odd=0

for i in numbers:
    if i%2==0:
        even+=1
    
    else:
        odd+=1
print(f"Even : {even}\nOdd : {odd}")'''


'''numbers = [1, 2, 3, 2, 4, 1, 5, 3]
n=[]
for i in numbers:
    if i not in n:
        n.append(i)
print(n)'''

# numbers = [1, 2, 3, 2, 4, 1, 5, 3]
# numbers.reverse()
# print(numbers)


'''
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
print(numbers[::-1])




numbers = [1, 2, 3, 2, 4, 1, 5, 3]
s=list(set(numbers))
print(s[-2])
'''

'''
numbers = [0, 1, 0, 3, 12, 0, 5]
l=[]
m=[]
for i in numbers:
    if i==0:
        l.append(i)
    else:
        m.append(i)


m.extend(l)
print(m)
'''


'''a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]


s=[]
for i in a:
    if i in b:
        s.append(i)
print(s)'''


'''
numbers = [1, 2, 2, 3, 3, 3, 4, 4]

n={}
for i in numbers:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)
'''

'''
s = "programming"
vow='aeiouAEIOU'
vow_count=0
cons=0

for i in s:
    if i in vow:
        vow_count+=1
    else:
        cons+=1
print(f"Vowel:{vow_count}\nCons:{cons}")
'''


'''s = "madam"
if s[::]==s[::-1]:
    print(True)
else:
    print(False)'''
    
'''s = "banana"
n={}

for i in s:
    if i in n:
        n[i]+=1
    else:
        n[i]=1
print(n)'''

'''s = "programming"
g=[]
for i in s:
    if i not in g:
        g.append(i)
print(''.join(g))'''

# s = "aabbcde"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1


# l=[]
# for i in n:
#     if n.get(i)==1:
#         l.append(i)
# print(l[0])


'''
s = "Python is very powerful language"
m=s.split(' ')
k=[]
for i in m:
    k.append(i)

print(m[i],max(k))
'''




'''
s = "hello python world"
h=s.split(' ')
m=[]
for i in h:
    m.append(i[::-1])
print(' '.join(m))
'''

s = "Python is very powerful languages"
# m=s.split(' ')
# h={}

# for i in m:
#     h[i]=len(i)
# print(h)

# s = "A8B3C2"
# for i in range(0,len(s),2):
#     print(f"{s[i]*int(s[i+1])}",end='')

# '''numbers = [1, 2, 3, 2, 4, 5, 1, 3]
# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
        
# print(n)
        
# s=max(n,key=n.get)
# print(s)'''


     
        
        
 
# s = "mississippi"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# f=max(n,key=n.get)     
# print(f)
    
        
# numbers = [10, 50, 30, 80, 60, 80]
# numbers=set(numbers)
# numbers=list(numbers)
# print(numbers[-2])

# numbers = [10, 15, 20, 25, 30, 35, 40]
# count=0
# for i in numbers:
#     if i%2==1:
#         count+=i
#     else:
#         pass
# print(count)
# s = "programming"
# v='aeiouAEIOU'

# count=0

# for i in s:
#     if i in v:
#         count+=1
# print(count)
        
# numbers = [10, 45, 20, 80, 60, 80]   
# print(numbers)
# numbers=set(numbers)  
# numbers=list(numbers)
# numbers.sort()
# print(numbers[-2])

    
# numbers = [1, 2, 2, 3, 4, 4, 5]
# lst=[]
# for i in numbers:
#     if i not in lst:
#         lst.append(i)
# print(lst)

# n={}
# for i in numbers:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)
        
# d=[]
# for k,v in n.items():
#     if v>1:
#         d.append(k)
# print(d)


# for k,v in n.items():
#     if v>1:
#         print(f"{k}:{v}")

    
# s = "banana"
# n={}
# for i in s:
#     if i in n:
#         n[i]+=1
#     else:
#         n[i]=1
# print(n)


# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]

# c=set(a)
# d=set(b)

# h=c.intersection(d)
# print(list(h))

    
   
# num=153
# n=str(num)
# t=len(n)
# lst=[]
# for i in n:
#     lst.append(int(i)**t)
# print(lst)

# if sum(lst)==num:
#     print('arm num')
# else:
#     print('not a arm number')

# def arm():
#     num_str = input('enter no here: ')
#     num = int(num_str)
#     leng = len(num_str)
    
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == num:
#         print('Hasan')
#     else:
#         print('ali')

# arm()
 

# num = int(input('Enter number: '))

# def arm(n):
#     num_str = str(n)
#     leng = len(num_str)
#     lst = []
#     for i in num_str:
#         lst.append(int(i) ** leng)
        
#     if sum(lst) == n:
#         print('Hasan')
#     else:
#         print('ali')

# arm(num)



# def armstrong_check(num):
#     number = str(num)
#     len_num = len(number)

#     lst = []
#     for i in number:
#         lst.append(int(i) ** len_num)

#     if sum(lst) == num:
#         return 'yes'
#     else:
#         return 'no'
    
    
# "abcdef" -> "acebdf"
# "12345" -> "13524"

# s='12345' 
# even_lst=[]
# odd_lst=[]
# for i in range(0,len(s)):
#     if i%2==0:
#         even_lst.append(s[i])
#     elif i%2 !=0:
#         odd_lst.append(s[i])
# even_lst.extend(odd_lst)
# final=''.join(even_lst)
# print(final)


# '''>>> keys = ['apple', 'banana', 'cherry']
# >>> values = [10, 20, 30, 40]
# >>> make_dict_from_elems_in_index(keys, values, 1) 
# {'banana': 20}
# >>> make_dict_from_elems_in_index(keys, values, -1) 
# {'cherry': 40}'''

# def dat(data):
#     date=[]
#     suit_value={'S':1,'H':2,'D':3,'C':4}
#     rank_value={'A':1,'J':11,'Q':12,'K':13}
#     suit=data[-1]
#     rank=data[:-1]
#     if suit in suit_value:
#         date.append(int(suit_value[suit]))
#     if rank in rank_value:
#         date.append(int(rank_value[rank]))
#     else:
#         date.append(int(rank))
#     print(tuple((date)))

# dat('7H')
    
'''
>>> rotate_even([1,2,3,4,5,6],1)
[5,2,1,4,3,6]
>>> rotate_even([1,2,3,4,5,6,7,8],3)
[3,2,5,4,7,6,1,8]
'''

# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)


# s=rotate_even([1,2,3,4,5,6],1)
# print(s)

# s=[1,2,3,4,5,6]
# even=s[0::2]
# print(even)

# lst=[1,2,3,4,5,6,7]  
# even=[]
# for i in lst:
#     even.append(str(i))
#     print(type(i))
# print(even)   
    
# st=''.join(even)
# print(st)
    



# s='''
# 2
# Hello World
# Good Night'''
# vow='aeiouAEIOU'
# f=s.strip()
# for i in f:
#     if i not in vow:
#         z=f.replace(i,'#')
# print(z)
    

# s='hasan'
# for i in s:
#     if i=='a':
#         k=s.replace(i,'M')
# print(k)
       



# import random

# def guess_number():
#     num=int(input('enter Your number: '))
#     no=random.randint(1,5)
    
#     if num==no:
#         print('Congratulations You Guess Number')
#     else:
#         print('Retry')
#         print(f"Number was {no}")


# guess_number()




# '''
# >>> rotate_even([1,2,3,4,5,6],1)
# [5,2,1,4,3,6]
# >>> rotate_even([1,2,3,4,5,6,7,8],3)
# [3,2,5,4,7,6,1,8]
# '''


# def rotate_odd(lst:list,k:int):
#     odd_list=lst[1::2]
#     if lst:
#         k=k%len(odd_list)
#         rotate_list=odd_list[-k:]+odd_list[:-k]
#         lst[1::2]=rotate_list
#         return lst
#     else:
#         return 'Empty list'


# l=[1,2,3,4,5,6,7]
# s=rotate_odd(l,5)
# print(s)


# k=4
# s=[1,2,3,4,5,6,7]
# sum=[]

# for i in range(len(s)):
#     for j in range(i+1,len(s)):
#         if not i==j:
#             if s[i]+s[j]==8:
#                 sum.append((i,j))
# print(tuple(sum))


# s=input('''
#     1
#     hello from me
#     welcome
     
#     ''')
# vw='aeiouAEIOU'
# l=s.strip()
# for i in s:
#     if i not in vw:
#         s=s.replace(i,'#')
# print(s)



# def rotate_even(lst,k):
#     even=lst[0::2]
#     if even:
#         k=k%len(even)
#         rotate_even=even[-k:]+even[:-k]
#         result=list(lst)
#         result[0::2]=rotate_even
#         return result
#     else:
#         return list(lst)
        
# l=[1,2,3,4,5,6]       

# s=rotate_even(l,2)
# print(s)

 



# def rotate_even(lst, k):
#   evens = lst[0::2]
#   if evens:
#     k = k % len(evens)
#     # Rotate right by slicing
#     rotated_evens = evens[-k:] + evens[:-k]

#     result = list(lst)
#     result[0::2] = rotated_evens
#     return result
#   return list(lst)

# num=[3,1,2]
# print(num)
# print(sorted(num))
# print(num.sort())
 

# two='''2
# Python Programming
# Data Science''' 

# sp=two.split('\n')
# print(sp)
# vow='aeiouAEIOU'
# l=[]
# for i in sp[1:]:
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#                 l.append(j)
# print(''.join(l))
            
            
    
# two = '''2
# Python Programming
# Data Science'''

# sp = two.split('\n')
# vow = 'aeiou'

# for i in sp[1:]:
#     l = []  
    
#     for j in i:
#         if j.isalpha() and j.lower() not in vow:
#             l.append('#')
#         else:
#             l.append(j)
    
#     print(''.join(l))
        

    
# def rv(n:str):
#     l=''
#     line=n.split('\n')
#     s=len(line)-2
#     for i in line[1:]:
#         for j in i[::-1]:
#             l+=j 
       
#     return l

# s=rv(two)
# print(s)
 

# result = -2 ** 2 + 5 // 2 * 3

# print(result)

# result = 3 + 2 > 7 - 4 and not 3 == 7
# print(result)

# Armstrong number checker: Check whether the input number is an Armstrong number (sum of its own digits each raised to the power of the number of digits equals the number itself).
# Name: armstrong_check
# Inputs: number:int
# Output: "yes" if it's an Armstrong number, "no" otherwise.



# def armstrong_check():
#     user_num=int(input())
#     str_num=str(user_num)
#     len_num=len(str_num)
#     lum=[]
#     for i in str_num:
#         lum.append(int(i)**len_num)
#     if sum(lum)==user_num:
#         return True
#     else:
#         return False
    
# f=armstrong_check()
# print(f)  
        

# def factorial(n:int):
#     total=1
#     for i in range(n):
#         total*=n-i
#     return total
    

# s=factorial(5)
# print(s)

# Vowel counter: Count the number of vowels in a string.
# Name: vowel_count
# Inputs: text:str
# Output: the count of vowels (as an integer).


# str_n=input()
# vow='aeiou'
# count=0
# for i in str_n:
#     if i.lower() in vow:
#         count+=1
# print(count)
        

# p=[3,6,9]
# q=p
# r=p.copy()
# s=p[:]

# q.append(12)
# r.insert(0,0)
# p.remove(6)

# print(p,q,r,s)

# >>> format_as_second_comma_first(('hello', 'python'))
# 'python, hello'
# >>> format_as_second_comma_first((1, 2))
# '2, 1'

# >>> rotate_list([1, 2, 3, 4, 5], 2)
# [4, 5, 1, 2, 3]

# s=[1, 2, 3, 4, 5]
# k=5
# # k=k%len(s) 

# t=s[-k:]+s[:-k]
# print(t)

# k=(1, 2, 3, 4, 5, 6)
# (2, 1, 4, 3, 6, 5)

# s=list(k)

# for i in range(0,len(s),2):
#     s[i],s[i+1]=s[i+1],s[i]
# print(tuple(s))
     
# s=([1, 2, 3], [3, 4, 5])
# {1, 2, 4, 5}

# l1=[1, 2, 3]
# l2=[3, 4, 5]

# result = set(l1) ^ set(l2)
# print(result)


# s1='aapple'
# s2='balal'
# l=[]

# for i in s1:
#     if i in s2:
#         if i not in l:
#             l.append(i)
# print(''.join(sorted(l)))

# s='''2
# Hello World
# Good Night'''

# l=[]

# for i in s.split('\n')[1:]:
#     l.clear()
#     for j in i:
#         if j.isalpha() and j.lower() not in 'aeiou':
#             l.append('#')
#         else:
#             l.append(j)
#     print(''.join(l))
    

# x=1
# def f():
#     x+=1
#     print(x)
# f()

# a = [1, 2, 3]
# b = [1, 2, 3]
# c = a

# print(a == b) 
# print(a is b)  
# print(c)

# result = None
# if result is None:
#     print("No value")

# def pat(n:int):
# #     for i in range(n,-1,-1):
# #         if i>0:
# #             print((n-i)*' '+"\\"+(i+i-1)*' '+'/')
# #         elif i==0:
# #             print((n-i)*' '+"X")
#     for i in range(1,n+1):
#         print((n-i)*' '+"/"+(i+i-1)*' '+'\\')
      
# pat(3)

# a=3
# b=4
# c=5

# if a<=b<=c and (a%2==0 or b%2==0):
#     if a**2+b**2==c**2:
#         print(True)
#     else:
#         print('not right')


        
# s='Hasankhant'

# for i in s[len(s)//2:]:
#     if i in 'Aa':
#         print(True)
   
# l='1a2h3j4k58'   
# even=l[0::2]
# odd=l[1::2]

# if even.isdigit() and odd.isalpha():
#     print(True)
# else:
#     print(False)


# s = "whenwhat"
# sec=s[len(s)//2:]
# k='Aa'

# if len(s)%2==0:
#     if 'a' in sec.lower():
#         print(True)
#     else: 
#         print(False)
    
                   
# passage = '''
# word1 Word2 word3 word4 text1 text2
# text3 Text4 word5 text5 word6
# python1 python2 Python3
# '''

# s=passage.split()
# print(s)

# f = [1, 2, 3, 4, 5, 6]

# if len(f)>3:
#     print(f[3:])
# else:
#     print(f.clear())

# with open('hsn.txt','r') as hsn:
#     hsn.write('hello from me \n')
#     hsn.writelines('i am from here')
#     hsn.write('you are good\n')
#     hsn.write('hi you are good')
    
# cont=hsn.read()
# print(cont)
  

# f="abcdefghijklmnopqrstuvwxyz"    
# k="this is not a pangram"
# s="the quick brown fox jumps over the lazy dog"

# al='abcdefghijklmnopqrstuvwxyz'

# l={}
# for i in al:
#     if i in f:
#         if i in l:
#             l[i]+=1
#         else:
#             l[i]=1
#     else:
#         l[i]=0
    
# if l[i]==0:
#     print('False')
# else:
#     print('True')
        
  
# books_data = [
#     ("978-3-16-148410-0", 150, "English", "Thriller"),
#     ("978-0-14-103620-2", 450, "Tamil", "Fantasy"),
#     ("978-1-4028-9467-2", 200, "English", "Fiction"),
#     ("978-0-393-04002-2", 350, "Hindi", "History"),
#     ("978-0-06-112008-4", 300, "English", "Fiction"),
#     ("978-1-60413-970-0", 175, "Bengali", "Mystery"),
#     ("978-0-7432-7356-5", 420, "English", "Science Fiction"),
#     ("978-1-56619-909-4", 100, "Tamil", "Romance"),
#     ("978-1-4088-4994-7", 270, "Telugu", "Biography"),
#     ("978-0-374-53243-2", 540, "English", "Thriller")
#     ]

# for i in books_data[0:2]:
#     if i[1]<200:
#         print(i)
    


# h= ("978-3-16-148410-0", 150, "English", "Thriller")

# for i in h:
#     print(i)


# s=['a','b','c','d','e','f','g','h']
# z=3
# idx=0

# while idx<len(s):
#     for i in range(z-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1
#     for i in range(z-1,0,-1):
#         if idx<len(s):
#             print(' '*(z-i)+s[idx])
#             idx+=1

# s="A man, a plan, a canal, Panama!"
# l=''
# for i in s:
#     if i.isalpha():
#         l+=i.lower()
# print(l)



# k=passage.splitlines()
# print(k)
# l=''.join(k)
# f=l.split(' ')

# dic={}

# for i in f:
#     if i[0] in dic:
#         dic[i[0]]+=1
#     else:
#         dic[i[0]]=1
# print(dic)

 

# employee_list = [
#    
#     {'employee_id': 2, 'tasks_completed': 60, 'hours_worked': 90},
#     {'employee_id': 3, 'tasks_completed': 60, 'hours_worked': 100},
#     {'employee_id': 4, 'tasks_completed': 50, 'hours_worked': 100},
#     {'employee_id': 5, 'tasks_completed': 10, 'hours_worked': 30},
# ]

# for i in employee_list:
#     print(i.values())
        


        
'''add_middle_elems_to_ends_in_even_length_tuple((10, 20, 30, 40)) → (20, 10, 40, 30)
add_middle_elems_to_ends_in_even_length_tuple(("Lenovo", "Dell", "HP", "Asus")) → ("Dell", "Lenovo", "Asus", "HP")'''


# mjn=[10, 20, 30, 40]

# mi=l 
# l=mjn.pop(mi)
# mjn.insert(0,20)
# print(l)
# print(m)

# if len(s)%2==0:
#     mid=len(s)//2
#     print(s[mid-1])
    


            
# strings = [
#     "misunderstanding", "inconsiderately", 
#     "characters", "computers"
# ]           
    
# print(strings)   
# cont=0      
# for i in strings:
#     le=len(i) 
#     if le%3==0 or le%5==0:
#         cont+=1
# print(cont)
        
    
       
# s='alpha'
# print(s.split())

# l=''
# for i in range(len(s)):
#     if i!=1:
#         if i!=len(s)-2:
#             l+=s[i]
        
# print(l)
    
        
# s=["Bulb", "defd", "civic", "Noon", "lol"]


# l=0
# for i in s:
#     if len(i)>=2:
#         if i[0].lower()==i[-1].lower() and i[1].lower()!=i[-2].lower():
#                 l+=1
# print(l)
        
# s=[1,2,3,4,5,6]

# l={}

# for i in s:
#     if i not in l:
#         l[i%3]=i
# print(l)
    
    
# s='kello wold'
# k='why not'
# m=s.split(' ')
# l=m[0]+' '
# if m[0]=='Hello' or m[0]=='Hi':
#     print(True)
# else:
#     print(False)

     
    
# s = 'a b c'
# expected = 'a1b3c'

# k=''

# for i,idx in enumerate(s):
#     if i==' ':
#         k+=str(idx)
#     else:
#         k+=i
# print(k)
        

# key = ['apple', 'banana', 'cherry']
# value = [10, 20, 30, 40]  
# l=-1

# dic={}
# dic[key[l]]=value[l]
# print(dic)

# l = [1, 2, 2, 3, 4, 5, 5, 6, 9]


# s=[]
# even=0
# odd=0
# m={}
# for i in l:
#     if i not in s:
#         s.append(i)

# for j in s:
#     if j%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"'even':{even},'odd':{odd}")

# m['even']=even
# m['odd']=odd

# print(m)



# s='Computer,science,is,amazing'
# count=0
# l=s.split(',')
# print(l)
# vow='aeiou'
# m=[]
# z=[]
# for i in l:
#     count=0
#     for j in i:
#         if j.lower() in vow:
#             count+=1
#     m.append((i,count))
# for wrd,dgt in m:
#     z.append(f'{wrd}({dgt})')
# print(' '.join(z))
    

# s="5x -2= 13"
# a=s.replace('x',' ').replace('=',' ').split()
# if len(a)==3:
#     print(float(int(a[2])-int(a[1]))/int(a[0]))
    
# else:
#     print(float(int(a[-1])/int(a[0])))
    


# print(sum([[1],[2,3],[]]))

# n=2
# s=[2, 3, 5, 7]
# sm=0

# for i in range(len(s)-1,0,-1):
#     sm+=s[(len(s)-1)-i]*n**i
# print(sm+s[-1])
    
    
    
# def is_three_digit_and_digit_sum_divisible_by_k(num:int,k:int):
#     total=0
#     if len(str(num))==3 and num>0:
#         for i in str(num):
#             total+=int(i)
#         if total%k==0:
#             return True
#         else:
#             return False
#     else:
#         return False
    
        
# s=is_three_digit_and_digit_sum_divisible_by_k(807,5)
# print(s)     
        
        
    
# def remove_second_and_second_last(s:str):
#     if len(s)>=4:
#         l=s[0:1]+s[2:-2]+s[-1:]
#         return l
#     else:
#         return ' '
    

        
# print(remove_second_and_second_last('afhb'))   
          


# l=[7,9,11,13,25,27,29]
# b=7
# d={}

# for i in l:
#     if i%b not in d:
#         d[i%b]=i
        
#     else:
#         d[i%b]=i
    
         
# print(d)
# user = {
#     "name": "Ali",
#     "role": "Data Analyst",
#     "skills": ["Python", "SQL", "Power BI"],
# }

# user['name']='Ali'

    
# print(user)

      
    
   



    







        


    
    
    
  

      
    
   



    







        


    
    
    
  

      
    
   



    







        


    
    
    
  

      
    
   



    







        


    
    
    
  
