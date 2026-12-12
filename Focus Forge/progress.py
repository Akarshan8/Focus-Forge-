import storage

#study planner

#load story progress

def load_progress():
    data = storage.load_data()

    study_minutes = data.get("study_minutes", 0)
    completed_sessions = data.get("completed_sessions", 0)

    return study_minutes, completed_sessions

#Add completed study time
def add_study_time(minutes):
    data = storage.load_data()

    data["study_minutes"] = data.get("study_minutes", 0) + minutes
    data["completed_sessions"] = data.get("completed_session", 0) +1

    storage.save_data(data)
    