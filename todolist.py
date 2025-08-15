def task():
    tasks = []  # List to store tasks
    print("......WELCOME TO TO-DO LIST MANAGEMENT APPLICATION......")

    # Step 1: Add initial tasks
    total_task = int(input("Enter how many tasks you want to add: "))
    for i in range(1, total_task + 1):
        task_name = input(f"Enter task {i}: ")
        tasks.append(task_name)

    print(f"Today's task are :\n{tasks}")

    # Step 2: Start operations loop
    
    while True:
        print("\n--- MENU ---")
        print("1 - ADD")
        print("2 - UPDATE")
        print("3 - DELETE")
        print("4 - VIEW")
        print("5 - EXIT")
        operation = int(input("Choose an option (1-5): "))

        if operation == 1:
            new_task = input("Enter the new task to add: ")
            tasks.append(new_task)
            print(f"Task '{new_task}' added successfully.")

        elif operation == 2:
            print(f"Current tasks: {tasks}")
            old_task = input("Enter the exact task you want to update: ")
            if old_task in tasks:
                new_task = input("Enter the new task: ")
                index = tasks.index(old_task)
                tasks[index] = new_task
                print(f"Task '{old_task}' updated to '{new_task}'.")
            else:
                print("Task not found.")

        elif operation == 3:
            print(f"Current tasks: {tasks}")
            task_to_delete = input("Enter the task you want to delete: ")
            if task_to_delete in tasks:
                tasks.remove(task_to_delete)
                print(f"Task '{task_to_delete}' deleted.")
            else:
                print("Task not found.")

        elif operation == 4:
            print("Your current tasks:")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}.{t}")

        elif operation == 5:
            print("Closing the program...")
            break

        else:
            print("Invalid option. Please choose a number between 1 and 5.")

# Run the function
task()

                    
                         
