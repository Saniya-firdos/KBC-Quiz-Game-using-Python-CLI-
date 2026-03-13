questions=[
    ["what is the capital of india?",
     "A.Mumbai", "B.Delhi", "C.Kolkata", "D.Chennai","B"],
     ["which language is used for web devlopment?",
      "A.HTML", "B.Python", "C.Java", "D,C++","A"],
      ["Who developed Python?",
     "A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Bjarne Stroustrup", "C"],
     ["What is 5 + 3?",
     "A. 6", "B. 7", "C. 8", "D. 9", "C"]

]
prize=0
for q in questions:
     print("\n",q[0])
     print(q[1])
     print(q[2])
     print(q[3])
     print(q[4])

     ans = input("enter your answer (A/B/C/D):").upper()
     if ans==q[5]:
          prize+=1000
          print("your answer is correct! you won ₹",prize)
     else:
        print("Wrong Answer!")
        break

  

print("\ngame over!")
print("the final amount you take home:₹ ",prize)
