def check_alert(density):

    if density >= 80:
        return {
            "status": "CRITICAL",
            "message": "High crowd density! Inform event safety staff."
        }

    elif density >= 60:
        return {
            "status": "WATCH",
            "message": "Crowd density is increasing. Monitor this zone."
        }

    else:
        return {
            "status": "NORMAL",
            "message": "Crowd density is within the demo threshold."
        }


# Example
result = check_alert(88)

print("Status:", result["status"])
print("Alert:", result["message"])
