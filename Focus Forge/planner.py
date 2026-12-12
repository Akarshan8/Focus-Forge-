
import storage

# Daily Planner for FocusForge


# Load saved activities
def load_activities(activity_listbox):
    data = storage.load_data()

    for activity in data["activities"]:
        activity_listbox.insert("end", activity)


# Adding  new activity
def add_activity(activity_entry, activity_listbox):
    activity = activity_entry.get().strip()

    if activity != "":
        activity_listbox.insert("end", activity)
        activity_entry.delete(0, "end")

        data = storage.load_data()
        data["activities"] = list(activity_listbox.get(0, "end"))
        storage.save_data(data)


# Deleting activity
def delete_activity(activity_listbox):
    selected_activity = activity_listbox.curselection()

    if selected_activity:
        index = selected_activity[0]
        activity_listbox.delete(index)

        data = storage.load_data()
        data["activities"] = list(activity_listbox.get(0, "end"))
        storage.save_data(data)
