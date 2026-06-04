from menu import menu
def task():
    tasks = []  # empty list
    print("-----WELCOME TO YOUR TO-DO-LIST-----")

    total_task = int(input("enter how many task you want to add =")) #5
    for i in range(1,total_task+1):
        task_name = input("Enter task {}".format(i))
        tasks.append(task_name)

    print("Today's tasks are \n {}".format(tasks))

    while True:
        menu()
        try:
            ch = int(input("Enter UR Choice:"))
            if ch == 1:
                add = input("Enter task you want to add = ")
                tasks.append(add)
                print("Task {} has been successfully added".format(add))

            elif ch == 2:
                updated_val = input("Enter the task name you want to update =")
                if updated_val in tasks:
                    up = input("Enter new task = ")
                    ind = tasks.index(updated_val)
                    tasks[ind] = up
                    print("Updated task{}".format(up))

            elif ch == 3:
                del_val = input("which task you want to delete")
                if del_val in tasks:
                    ind = tasks.index(del_val)
                    del tasks[ind]
                    print("Task {} has been deleted".format(del_val))

            elif ch == 4:
                print(tasks)

            elif ch == 5:
                print("Thank you for using this to_do_list")
                break
        except ValueError:
            print("\tDon't Enter alphanumerics,strs and symbols for Choice--try again")

task()
