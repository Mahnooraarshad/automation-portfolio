import csv

with open("01-lead-drip-workflow/leads_sample.csv", newline="") as f:
    for row in csv.DictReader(f):
        days = int(row["days_since_contact"])
        if row["status"] == "new":
            action = "send_welcome_email"
        elif days >= 5:
            action = "send_followup_reminder"
        else:
            action = "wait_in_sequence"
        print(f"{row['lead_id']} ({row['channel']}) -> {action}")
