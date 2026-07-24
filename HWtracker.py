total_homework= 8
original_count= total_homework
print(f" You have {original_count} homeworks to finish today!\n")

completed_count=0
hw_num=1

while hw_num <= total_homework:

    if hw_num == 1: next_hw = "doing your Maths Homework"
    elif hw_num == 2: next_hw = "doing your Computer Science Homework"
    elif hw_num == 3: next_hw = "doing your Art & Crafts Homework"
    elif hw_num == 4: next_hw = "doing your Biology Homework"
    elif hw_num == 5: next_hw = "doing your History Homework"
    elif hw_num == 6: next_hw = "doing your Geography Homework"
    elif hw_num == 7: next_hw = "doing your Physics Homework"
    elif hw_num == 8: next_hw = "doing your Chemistry Homework"
    else: next_hw = "doing your Religion Homework"

    answer= input(f"Have you finished {next_hw}? (yes/no):")

    if answer == "yes":
        completed_count +=1
        hw_num +=1
        print("Great Job! Homework completed.")
    else:
        print("Okay, finish it and check again.")
    
    print("Homeworks remaining: ", total_homework - completed_count)
    print()

print("==== ALL HOMEWORKS COMPLETED! ====")
print("Great work finishing your entire homeworks today!\n")


print("\n ==== HOMEWORK CHECKLIST SUMMARY ====")
print("Homeworks Assigned Today: ",original_count)
print("Homeworks Completed: ",completed_count)
print("Homeworks Remaining: ",total_homework - completed_count)
print("==================================")
