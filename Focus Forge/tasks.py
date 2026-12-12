import storage

# Task Manager for FocusForge

#load data

def load_tasks(task_listbox):
    data = storage.load_data()
    for task in data ["tasks"]:
        task_listbox.insert("end", task)


# Add a new task
def add_task(task_entry, task_listbox):
    task = task_entry.get().strip()

    if task != "":
        task_listbox.insert("end", "□ " + task)
        task_entry.delete(0, "end")

        data = storage.load_data()
        data["tasks"] = list(task_listbox.get(0, "end"))
        storage.save_data(data)

# Mark a task as completed
def mark_complete(task_listbox):
    selected_task = task_listbox.curselection()

    if len(selected_task) > 0:
        index = selected_task[0]
        task = task_listbox.get(index)

        if task.startswith("□ "):
            task = "✓ " + task[2:]

            task_listbox.delete(index)
            task_listbox.insert(index, task)

            data = storage.load_data()
            data["tasks"] = list(task_listbox.get(0, "end"))
            storage.save_data(data)


# Delete a task
def delete_task(task_listbox):
    selected_task = task_listbox.curselection()

    if len(selected_task) > 0:
        index = selected_task[0]
        task_listbox.delete(index)

        data = storage.load_data()
        data ["tasks"] = list(task_listbox.get(0, "end"))
        storage.save_data(data)