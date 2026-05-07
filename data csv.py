import csv
import random
from datetime import datetime, timedelta

# --- CONFIGURATION ---
NUM_RECORDS = 10000
NUM_USERS = 300
NUM_IPS = 80
FILE_NAME = "login_attempts.csv"

# Pre-generate users and IPs
users = [f"user_{i}" for i in range(NUM_USERS)]
ips = [f"192.168.1.{i}" for i in range(NUM_IPS)]
start_time = datetime(2025, 1, 1, 8, 0, 0)

data = []

# --- 1. NORMAL USER LOGIC (60% of data) ---
# Mostly Success, occasional fail (typo), unique IP per user
for _ in range(int(NUM_RECORDS * 0.6)):
    user = random.choice(users)
    ip = f"192.168.1.{users.index(user) % NUM_IPS}" # Sticky IP
    status = "SUCCESS" if random.random() > 0.15 else "FAIL"
    timestamp = start_time + timedelta(seconds=random.randint(0, 86400))
    data.append([timestamp.strftime('%Y-%m-%d %H:%M:%S'), user, status, ip])

# --- 2. BRUTE FORCE ATTACK (Same IP -> Same User -> Many FAILs) ---
# 50-100 rapid fails from one IP on one account
attacker_ip = "10.0.0.50"
target_user = "admin_01"
attack_time = start_time + timedelta(hours=2)
for i in range(100):
    attack_time += timedelta(seconds=2) # Very fast attempts
    data.append([attack_time.strftime('%Y-%m-%d %H:%M:%S'), target_user, "FAIL", attacker_ip])

# --- 3. CREDENTIAL STUFFING (Same IP -> Many Users -> FAIL) ---
# One IP trying 100 different usernames once each
stuffer_ip = "45.33.22.11"
stuff_time = start_time + timedelta(hours=5)
for i in range(100):
    stuff_time += timedelta(seconds=1)
    data.append([stuff_time.strftime('%Y-%m-%d %H:%M:%S'), users[i], "FAIL", stuffer_ip])

# --- 4. FALSE POSITIVE (Many FAILs -> SUCCESS) ---
# A user who forgot their password but eventually got it right
fp_user = "forgetful_bob"
fp_ip = "172.16.0.5"
fp_time = start_time + timedelta(hours=10)
for _ in range(8):
    fp_time += timedelta(minutes=2)
    data.append([fp_time.strftime('%Y-%m-%d %H:%M:%S'), fp_user, "FAIL", fp_ip])
data.append([(fp_time + timedelta(minutes=2)).strftime('%Y-%m-%d %H:%M:%S'), fp_user, "SUCCESS", fp_ip])

# Sort by timestamp and save
data.sort(key=lambda x: x[0])

with open(FILE_NAME, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "username", "status", "ip_address"])
    writer.writerows(data)

print(f"Dataset generated: {FILE_NAME}")