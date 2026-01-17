# Manual Steps to write to a file
# 1. Open notepad and create file
# 2. Write in the file
# 3. Close the file
#
# Mode
# Read mode: r
# Write mode: w
# Append mode: a
# Read/write: r+

f = open("F:\\Mission_job_change\\LearningPython\\writedemo.txt", "w")
f.write("This is first line"+"\n")
f.close()

f = open("F:\\Mission_job_change\\LearningPython\\writedemo.txt", "a")
l =[65,78,989,877,8787]
for items in l:
    f.write(str(items)+"\n")
f.close()