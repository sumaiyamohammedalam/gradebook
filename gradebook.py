# 1. Create subjects list
subjects = ["physics", "calculus", "poetry", "history"]

# 2. Create grades list
grades = [98, 97, 85, 88]

# 3. Create two-dimensional list manually
gradebook = [
    ["physics", 98],
    ["calculus", 97],
    ["poetry", 85],
    ["history", 88]
]

# 4. Print gradebook
print("Initial gradebook:")
print(gradebook)

# 5. Add computer science grade
gradebook.append(["computer science", 100])

# 6. Add visual arts grade
gradebook.append(["visual arts", 93])

# 7. Add 5 points to visual arts grade
# visual arts is at index -1 (last item) or index 5
gradebook[-1][1] += 5  # now 98

# 8. Switch poetry grade to Pass/Fail
# find poetry index
for subject in gradebook:
    if subject[0] == "poetry":
        subject.remove(subject[1])  # remove numeric grade
        # 9. Append "Pass"
        subject.append("Pass")
        break

# Print updated gradebook
print("\nUpdated gradebook:")
print(gradebook)

# 10. Combine with last semester gradebook
last_semester_gradebook = [
    ["latin", 96],
    ["biology", 98],
    ["chemistry", 97],
    ["music", 100]
]

full_gradebook = last_semester_gradebook + gradebook

# Print full gradebook
print("\nFull gradebook:")
print(full_gradebook)
