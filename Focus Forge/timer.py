
# Timer for FocusForge

import progress

focus_time = 25*60
break_time = 5 * 60

remaining_seconds = focus_time
timer_running = False
current_timer = "Focus"
current_session = 1


# Update timer display
def update_timer(timer_label):
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    timer_label.config(text=f"{minutes:02d}:{seconds:02d}")


# Update study progress display
def update_progress(progess_text, session_text):
    study_minutes, completed_sessions = progress.load_progress()

    progess_text.config(
        text=f"Total Study Time: {study_minutes} minutes"
    )

    session_text.config(
        text=f"Completed Sessions: {completed_sessions}"
    )


# Start the timer
def start_timer(root, timer_label, mode_label, status_label,
                progess_text, session_text):
    global timer_running

    if not timer_running:
        timer_running = True
        status_label.config(text="Running")

        countdown(
            root, timer_label, mode_label, status_label,
            progess_text, session_text
        )


# Pause the timer
def stop_timer(status_label):
    global timer_running

    timer_running = False
    status_label.config(text="Paused")


# Countdown function
def countdown(root, timer_label, mode_label, status_label,
              progess_text, session_text):

    global remaining_seconds
    global timer_running
    global current_timer
    global current_session

    if not timer_running:
        return

    if remaining_seconds > 0:
        remaining_seconds -= 1
        update_timer(timer_label)

        root.after(
            1000,
            lambda: countdown(
                root, timer_label, mode_label, status_label,
                progess_text, session_text
            )
        )

    else:
        status_label.config(text="Session complete!")

        if current_timer == "Focus":

            # Save completed study time
            progress.add_study_time(focus_time // 60)

            # Update progress display
            update_progress(progess_text, session_text)

            current_timer = "Break"
            remaining_seconds = break_time
            mode_label.config(text="Break")

        else:
            current_timer = "Focus"
            current_session += 1
            remaining_seconds = focus_time
            mode_label.config(text=f"Focus - Session {current_session}")

        update_timer(timer_label)

        # Automatically start the next session
        root.after(
            1000,
            lambda: countdown(
                root, timer_label, mode_label, status_label,
                progess_text, session_text
            )
        )


# Reset the timer
def reset_timer(timer_label, mode_label, status_label):
    global remaining_seconds
    global timer_running
    global current_timer
    global current_session

    timer_running = False

    current_session = 1
    current_timer = "Focus"
    remaining_seconds = focus_time

    mode_label.config(text="Focus - Session 1")
    status_label.config(text="Timer reset!")

    update_timer(timer_label)
