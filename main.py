import time
from plyer import notification

def reminder():
    notification.notify(
        title="Take a Break!",
        message="It's time to take a short break and stretch your legs.",
        timeout=10
    )
    time.sleep(30*60)

reminder()    