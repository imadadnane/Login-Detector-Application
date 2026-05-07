import random
import csv

# Configuration
NUM_RECORDS = 5000
START_TIMESTAMP = 1735000000

# User pools with different behavior patterns
NORMAL_USERS = [f"user{i}" for i in range(1, 51)]  # user1 to user50
SUSPICIOUS_USERS = [f"suspicious{i}" for i in range(1, 21)]  # suspicious1 to suspicious20
HACKERS = [f"hacker{i}" for i in range(1, 11)]  # hacker1 to hacker10
BOTS = [f"bot{i:03d}" for i in range(1, 16)]  # bot001 to bot015
ADMIN_USERS = ["admin", "root", "administrator", "sysadmin", "superuser"]

# IP pools
LEGITIMATE_IPS = [f"192.168.1.{i}" for i in range(10, 200)]
SUSPICIOUS_IPS = [f"10.0.0.{i}" for i in range(1, 100)]
ATTACK_IPS = [f"203.0.113.{i}" for i in range(1, 50)]
BOT_IPS = [f"172.16.0.{i}" for i in range(1, 100)]

def generate_login_attempt(timestamp, user_type="normal"):
    """Generate a single login attempt based on user type"""
    
    if user_type == "normal":
        username = random.choice(NORMAL_USERS)
        ip = random.choice(LEGITIMATE_IPS)
        # Normal users: 85% success rate
        status = "SUCCESS" if random.random() < 0.85 else "FAILED"
        
    elif user_type == "suspicious":
        username = random.choice(SUSPICIOUS_USERS)
        ip = random.choice(SUSPICIOUS_IPS)
        # Suspicious: 40% success rate (many failures)
        status = "SUCCESS" if random.random() < 0.40 else "FAILED"
        
    elif user_type == "hacker":
        username = random.choice(HACKERS)
        ip = random.choice(ATTACK_IPS)
        # Hackers: 10% success rate (brute force attempts)
        status = "SUCCESS" if random.random() < 0.10 else "FAILED"
        
    elif user_type == "bot":
        username = random.choice(BOTS)
        ip = random.choice(BOT_IPS)
        # Bots: 5% success rate (automated attacks)
        status = "SUCCESS" if random.random() < 0.05 else "FAILED"
        
    elif user_type == "admin":
        username = random.choice(ADMIN_USERS)
        ip = random.choice(LEGITIMATE_IPS[:20])  # Admin IPs are more restricted
        # Admins: 95% success rate
        status = "SUCCESS" if random.random() < 0.95 else "FAILED"
    
    return [timestamp, username, status, ip]

def generate_attack_pattern(start_time, attacker, ip, num_attempts):
    """Generate a burst attack pattern (consecutive failures)"""
    attacks = []
    for i in range(num_attempts):
        attacks.append([start_time + i, attacker, "FAILED", ip])
    return attacks

def generate_dataset(num_records):
    """Generate complete dataset with realistic patterns"""
    data = []
    timestamp = START_TIMESTAMP
    
    # Distribution of user types
    # 60% normal, 15% suspicious, 15% hacker, 8% bot, 2% admin
    user_type_distribution = (
        ["normal"] * 60 + 
        ["suspicious"] * 15 + 
        ["hacker"] * 15 + 
        ["bot"] * 8 + 
        ["admin"] * 2
    )
    
    i = 0
    while i < num_records:
        # Randomly decide if this is a burst attack (5% chance)
        if random.random() < 0.05 and i < num_records - 10:
            # Generate burst attack
            attacker = random.choice(HACKERS + BOTS)
            attack_ip = random.choice(ATTACK_IPS + BOT_IPS)
            burst_size = random.randint(5, 15)
            
            burst = generate_attack_pattern(timestamp, attacker, attack_ip, burst_size)
            data.extend(burst)
            i += burst_size
            timestamp += burst_size
            
        else:
            # Generate normal login attempt
            user_type = random.choice(user_type_distribution)
            attempt = generate_login_attempt(timestamp, user_type)
            data.append(attempt)
            i += 1
            
            # Increment timestamp (1-60 seconds between attempts)
            timestamp += random.randint(1, 60)
    
    return data[:num_records]  # Trim to exact size

# Generate the dataset
print(f"Generating {NUM_RECORDS} login records...")
dataset = generate_dataset(NUM_RECORDS)

# Write to CSV file
output_file = "data.csv"
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(dataset)

print(f"✓ Dataset generated successfully!")
print(f"✓ Saved to: {output_file}")
print(f"✓ Total records: {len(dataset)}")

# Generate statistics
total_failed = sum(1 for row in dataset if row[2] == "FAILED")
total_success = len(dataset) - total_failed
unique_users = len(set(row[1] for row in dataset))
unique_ips = len(set(row[3] for row in dataset))

print("\n--- Dataset Statistics ---")
print(f"Total Attempts:   {len(dataset)}")
print(f"Failed Logins:    {total_failed} ({total_failed*100/len(dataset):.1f}%)")
print(f"Successful Logins: {total_success} ({total_success*100/len(dataset):.1f}%)")
print(f"Unique Users:     {unique_users}")
print(f"Unique IPs:       {unique_ips}")

# Show sample of data
print("\n--- First 10 Records (Preview) ---")
for row in dataset[:10]:
    print(f"{row[0]},{row[1]},{row[2]},{row[3]}")

print("\n--- Last 10 Records (Preview) ---")
for row in dataset[-10:]:
    print(f"{row[0]},{row[1]},{row[2]},{row[3]}")