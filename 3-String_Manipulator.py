# asking input from user
Sentence = input("Please enter your sentence")


Original_Sentence  = Sentence 
characters_with_space = len(Sentence)
characters_without_space = len(Sentence.replace( " ",""))
Words_List = Sentence.split()
Total_Words = len(Words_List)
UpperCase = Sentence.upper()
Lower_Case = Sentence.lower()
Title_Case = Sentence.title()

# first word and last words
if Total_Words > 0 :
    First_word = Words_List[0]
    Last_word = Words_List[-1]
else:
    First_word = ""
    Last_word = ""

# Reverse Of The Sentence 
Reversed_Sentence = Sentence[::-1]


# RESULTS ARE

print("Original_Sentence =" , Original_Sentence)
print("characters_with_space =" , characters_with_space)
print("characters_without_space =",characters_without_space)
print("Words_List =" ,Words_List)
print("Total_Words =" , Total_Words)
print("UpperCase =",UpperCase)
print("Lower_Case =" ,Lower_Case)
print("Title_Case =", Title_Case)