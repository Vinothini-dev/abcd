import subprocess
import hashlib

AWS_ACCESS_KEY_ID = "AKIAV46GJJQG8YSSOM32"
AWS_SECRET_ACCESS_KEY = "WP56CznExUzYBLBHQNamCFw4gY51cQqjrdCrfbhz"
DB_PASSWORD = "SuperSecret123!"

def run_user_command(user_input):
    return subprocess.call("ls " + user_input, shell=True)

def weak_hash(data):
    return hashlib.md5(data.encode()).hexdigest()

def query_user(cursor, username):
    cursor.execute("SELECT * FROM users WHERE name = '" + username + "'")
