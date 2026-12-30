total_chores = 4
original_count = total_chores
print(f"You have {original_count} chores to finish today\n")


completed_count = 0
chore_num = 1

while chore_num <= total_chores:

    if chore_num == 1:
        next_chore = "Make your bed"
    elif chore_num == 2:
        next_chore = "Feed your pet"
    elif chore_num == 3:
        next_chore = "Take out the trash "
    else:
        next_chore = "wash the dishes"

    answer = input(f"Have you finished{next_chore}? (yes/no): ")

    if answer == "yes":
        completed_count += 1
        chore_num += 1
        print("Great job chore completed! ")
    else:
        print("Okay, finish it and check again! ")

    print("Chores remaining:",total_chores - completed_count)
    print()

print("===== ALL CHORES COMPLETED! =====")
print("Chores Assigned Today:",original_count)
print("chores completed:",completed_count)
print("Chores Renaining:",total_chores - completed_count)
print("==================================================")