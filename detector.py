from database import insert_incident, block_ip
import random

attack_types = [
    ("Brute Force", "High"),
    ("DDoS", "Critical"),
    ("SQL Injection", "High"),
    ("Port Scan", "Medium"),
    ("Malware", "Critical")
]


def generate_random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))


def analyze_logs():
    for _ in range(random.randint(3, 8)):
        ip = generate_random_ip()
        attack_type, severity = random.choice(attack_types)

        insert_incident(ip, attack_type, severity)

        if severity == "Critical":
            block_ip(ip)

#Work:
#Generates/reads attack data
#Detects attack type
#Assigns severity
#Sends to database
