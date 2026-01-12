import json

filename = 'task.json'

def get_meridian_indicator():
    while True:
        meridian_indicator = input("AM or PM ")
        if meridian_indicator.lower() not in ['am', 'pm']:
            continue
        else: 
            break
    return meridian_indicator

def get_start_time():
    print("Add your start time")
    while True:
        start_hour = input("hour ")
        if int(start_hour) >24 or int(start_hour) < 1:
            print("Invalid hour")
            continue
        else: 
            break
    
    while True:
        start_min = input("min ")
        if int(start_min) >60 or int(start_min) < 0:
            print("Invalid minute")
            continue
        else:
            break
    meridian_indicator = get_meridian_indicator() 
    return f"{start_hour} : {start_min} {meridian_indicator}"

def get_end_time():
    print("Add your end time")
    while True:
        end_hour = input("hour ")
        if int(end_hour) >24 or int(end_hour) < 1:
            print("Invalid hour")
            continue
        else:
            break
    while True:
        end_min = input("min ")
        if int(end_min) >60 or int(end_min) < 0:
            print("Invalid minute")
            continue
        else:
            break
    meridian_indicator = get_meridian_indicator()
    return f"{end_hour} : {end_min} {meridian_indicator}"


def create_task():
    task_title = input("Add the task title ")
    start_time = get_start_time()
    end_time = get_end_time()
    new_task = {"task_title" : task_title, "status" : "Uncompleted", "start_time" : start_time, "end_time" : end_time}

    return new_task

def add_task():
    new_task = create_task()
    with open(filename) as f:
        try:
            tasks = json.load(f)
        except json.JSONDecodeError:
            tasks = []
    
    tasks.append(new_task)

    with open(filename, 'w') as f:
        json.dump(tasks, f)
    
    print("New task has been added")
    
def delete_task():
    with open(filename, 'r') as f:
        try:
            tasks = json.load(f)
        except json.JSONDecodeError:
            print("No task is avaliable to delete")
        else:
            if len(tasks) == 0:
                print("No task is avaliable")
            else:
                list_task() 
                while True:
                    task_id = input("\nInput the task id ")
                    try:
                        task_id = int(task_id)
                    except ValueError:
                        print("Please input integers only")
                    else:
                        break
                try:
                    tasks.pop(task_id)
                except IndexError:
                    print(f"Task {task_id} does\'nt exist.")
                else:
                    with open(filename, 'w') as f:
                        json.dump(tasks, f)
                    print(f"Task {task_id} has been deleted")

def list_task():
    with open(filename, 'r') as f:
        try:
            tasks = json.load(f)
        except json.JSONDecodeError:
            print("No task is avaliable") 
        else:
            if len(tasks) == 0:
                print("No task is avaliable")
            else:
                for task in tasks:
                    print(f"Id: {tasks.index(task)}\nTask title: {task['task_title']}\nStart time: {task['start_time']}\nEnd time: {task['end_time']}\nStatus: {task['status']}\n")

def make_task_as_done():
    with open(filename, 'r') as f:
        try:
            tasks = json.load(f)
        except json.JSONDecodeError:
            print("No task is avaliable")
        else:
            if len(tasks) == 0:
                print("No task is avaliable")
            else:
                list_task()
                while True:
                    task_id = input("\nInput the task id ")
                    try:
                        task_id = int(task_id)
                    except ValueError:
                        print("Please input integers only")
                    else:
                        break
                try:
                    if tasks[task_id]['status'] == 'completed':
                        print(f"task {tasks.index(tasks[task_id])} has already been completed")
                    else:
                        tasks[task_id]['status'] = 'completed'
                        tasks[task_id].update()
                        print(f"Task {tasks.index(tasks[task_id])} has been updated")
                except IndexError:
                    print(f"Task {task_id} does\'nt exist.")
                else:       
                    with open(filename, 'w') as f:
                        json.dump(tasks, f)
    

def promt_user():
    print("\nselect\n1 to add a task\n2 to list your tasks\n3 to mark a task as completed\n4 to delete a task\n5 to exit\n\n")



print("\n\nHey there, welcome back")
while True:
    promt_user()
    user_input = input()
    if user_input == '1':
        add_task()
    elif user_input == '2':
        list_task()
    elif user_input == '3':
        make_task_as_done()
    elif user_input == '4':
        delete_task()
    elif user_input == '5':
        break