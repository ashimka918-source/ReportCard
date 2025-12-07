# ---------------- INPUT ----------------
OPTI = input("Whats your first optional subject?(Optional Math or Economics): ")
OPTII = input("Whats your second optional subject?(Computer or Account): ")  

ENG = int(input("Enter your English marks: "))
NEP = int(input("Enter your Nepali marks: "))
MATH = int(input("Enter your Math marks: "))
SCI = int(input("Enter your Science marks: "))
SOC = int(input("Enter your Social Studies marks: "))

if OPTI.lower() == "math":
    OPT1 = int(input("Enter your Optional Math marks: "))
elif OPTI.lower() == "economics":
    OPT1 = int(input("Enter your Economics marks: "))

if OPTII.lower() == "computer":
    OPT2 = int(input("Enter your Computer marks: "))
elif OPTII.lower() == "account":
    OPT2 = int(input("Enter your Account marks: "))

# ---------------- ENGLISH ----------------
if ENG >= 67.5:
    ENG_GRADE = 4
elif ENG >= 60:
    ENG_GRADE = 3.6
elif ENG >= 53.5:
    ENG_GRADE = 3.2
elif ENG >= 46.5:
    ENG_GRADE = 2.8
elif ENG >= 39:
    ENG_GRADE = 2.4
elif ENG >= 31.5:
    ENG_GRADE = 2
elif ENG >= 27:
    ENG_GRADE = 1.6
else:
    ENG_GRADE = 0
ENG_WGP = ENG_GRADE * 3.75 + 5

# ---------------- NEPALI ----------------
if NEP >= 67.5:
    NEP_GRADE = 4
elif NEP >= 60:
    NEP_GRADE = 3.6
elif NEP >= 53.5:
    NEP_GRADE = 3.2
elif NEP >= 46.5:
    NEP_GRADE = 2.8
elif NEP >= 39:
    NEP_GRADE = 2.4
elif NEP >= 31.5:
    NEP_GRADE = 2
elif NEP >= 27:
    NEP_GRADE = 1.6
else:
    NEP_GRADE = 0
NEP_WGP = NEP_GRADE * 3.75 + 5

# ---------------- SCIENCE ----------------
if SCI >= 67.5:
    SCI_GRADE = 4
elif SCI >= 60:
    SCI_GRADE = 3.6
elif SCI >= 53.5:
    SCI_GRADE = 3.2
elif SCI >= 46.5:
    SCI_GRADE = 2.8
elif SCI >= 39:
    SCI_GRADE = 2.4
elif SCI >= 31.5:
    SCI_GRADE = 2
elif SCI >= 27:
    SCI_GRADE = 1.6
else:
    SCI_GRADE = 0
SCI_WGP = SCI_GRADE * 3.75 + 5

# ---------------- MATH ----------------
if MATH >= 67.5:
    MATH_GRADE = 4
elif MATH >= 60:
    MATH_GRADE = 3.6
elif MATH >= 53.5:
    MATH_GRADE = 3.2
elif MATH >= 46.5:
    MATH_GRADE = 2.8
elif MATH >= 39:
    MATH_GRADE = 2.4
elif MATH >= 31.5:
    MATH_GRADE = 2
elif MATH >= 27:
    MATH_GRADE = 1.6
else:
    MATH_GRADE = 0
MATH_WGP = MATH_GRADE * 3.75 + 5

# ---------------- SOCIAL ----------------
if SOC >= 67.5:
    SOC_GRADE = 4
elif SOC >= 60:
    SOC_GRADE = 3.6
elif SOC >= 53.5:
    SOC_GRADE = 3.2
elif SOC >= 46.5:
    SOC_GRADE = 2.8
elif SOC >= 39:
    SOC_GRADE = 2.4
elif SOC >= 31.5:
    SOC_GRADE = 2
elif SOC >= 27:
    SOC_GRADE = 1.6
else:
    SOC_GRADE = 0
SOC_WGP = SOC_GRADE * 3 + 4

# ---------------- OPTIONAL I (Math/Economics) ----------------
if OPTI.lower() in ["math", "economics"]:
    if OPT1 >= 67.5:
        OPT1_GRADE = 4
    elif OPT1 >= 60:
        OPT1_GRADE = 3.6
    elif OPT1 >= 53.5:
        OPT1_GRADE = 3.2
    elif OPT1 >= 46.5:
        OPT1_GRADE = 2.8
    elif OPT1 >= 39:
        OPT1_GRADE = 2.4
    elif OPT1 >= 31.5:
        OPT1_GRADE = 2
    elif OPT1 >= 27:
        OPT1_GRADE = 1.6
    else:
        OPT1_GRADE = 0
    OPT1_WGP = OPT1_GRADE * 3 + 4

# ---------------- OPTIONAL II (Computer/Account) ----------------
if OPTII.lower() == "computer":
    if OPT2 >= 45:
        OPT2_GRADE = 4
    elif OPT2 >= 40:
        OPT2_GRADE = 3.6
    elif OPT2 >= 35:
        OPT2_GRADE = 3.2
    elif OPT2 >= 30:
        OPT2_GRADE = 2.8
    elif OPT2 >= 25:
        OPT2_GRADE = 2.4
    elif OPT2 >= 20:
        OPT2_GRADE = 2
    elif OPT2 >= 17.5:
        OPT2_GRADE = 1.6
    else:
        OPT2_GRADE = 0
    OPT2_WGP = OPT2_GRADE * 2 + 8
elif OPTII.lower() == "account":
    if OPT2 >= 67.5:
        OPT2_GRADE = 4
    elif OPT2 >= 60:
        OPT2_GRADE = 3.6
    elif OPT2 >= 53.5:
        OPT2_GRADE = 3.2
    elif OPT2 >= 46.5:
        OPT2_GRADE = 2.8
    elif OPT2 >= 39:
        OPT2_GRADE = 2.4
    elif OPT2 >= 31.5:
        OPT2_GRADE = 2
    elif OPT2 >= 27:
        OPT2_GRADE = 1.6
    else:
        OPT2_GRADE = 0
    OPT2_WGP = OPT2_GRADE * 3 + 4

# ---------------- FINAL CGPA ----------------
TOTAL_WGP = ENG_WGP + NEP_WGP + MATH_WGP + SCI_WGP + SOC_WGP + OPT1_WGP + OPT2_WGP
CGPA = TOTAL_WGP / 32

# ---------------- TOTAL MARKS ----------------
total_marks = ENG + NEP + MATH + SCI + SOC + OPT1 + OPT2
if OPTII.lower() == "computer":
    total_marks += 200
else:
    total_marks += 175

# ---------------- OUTPUT ----------------
print(f"Your final CGPA is: {CGPA:.2f}"
      f"\nYour total marks are: {total_marks} out of 700"
      f"\nYour total weighted grade point is: {TOTAL_WGP:.2f}"
      f"\nYour percentage is: {total_marks/700*100:.2f}%"
      f"\nThank you for using the report card generator!")
