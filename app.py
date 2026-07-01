from flask import Flask, render_template
from detector import analyze_logs
from database import init_db, get_incidents, get_blocked_ips, clear_all 

app = Flask(__name__)
init_db()
clear_all()

@app.route("/")
def dashboard():
    analyze_logs()

    incidents = get_incidents()
    blocked_ips = get_blocked_ips()

    total_attacks = len(incidents)
    critical_attacks = len([x for x in incidents if x[3] == "Critical"])
    high_attacks = len([x for x in incidents if x[3] == "High"])

    return render_template(
        "dashboard.html",
        incidents=incidents,
        blocked_ips=blocked_ips,
        total_attacks=total_attacks,
        critical_attacks=critical_attacks,
        high_attacks=high_attacks
    )


if __name__ == "__main__":
    app.run(debug=True)


#Work:

#Starts Flask server
#Runs detection
#Gets incidents
#Sends data to dashboard