import os
import bcrypt
import pwinput

DB_FILE = "db.txt"


def load_users():
  """Read db.txt"""
  users = {}
  if not os.path.exists(DB_FILE):
    return users

  with open(DB_FILE, "r", encoding="utf-8") as f:
    for line in f:
      line = line.strip()
      if not line:
        continue
      parts = line.split(" ", 1)
      if len(parts) == 2:
        username, hashed_str = parts
        users[username] = hashed_str.encode("utf-8")
  return users


def create_account():
  username = input("Enter a username: ").strip()
  if not username or " " in username:
    print("Invalid username. Please enter a non-empty username without spaces.")
    return

  users = load_users()
  if username in users:
    print(f"Account '{username}' already exists.")
    return

  password = pwinput.pwinput(prompt="Enter a password: ")
  salt = bcrypt.gensalt()
  hashed = bcrypt.hashpw(password.encode("utf-8"), salt)

  with open(DB_FILE, "a", encoding="utf-8") as f:
    f.write(f"{username} {hashed.decode('utf-8')}\n")

  print(f"Account '{username}' created.")


def login():
  """Authenticate an existing user against the stored bcrypt hash in db.txt"""
  username = input("Enter your username: ").strip()
  password = pwinput.pwinput(prompt="Enter your password: ")

  users = load_users()
  if username not in users:
    print("Login denied: invalid username or password.")
    return

  if bcrypt.checkpw(password.encode("utf-8"), users[username]):
    print(f"Login successful! Welcome, {username}.")
  else:
    print("Login denied: invalid username or password.")


def main():
  print("(1) Create an account")
  print("(2) Login into an existing account")
  choice = input("Select an option (1 or 2): ").strip()

  if choice == "1":
    create_account()
  elif choice == "2":
    login()
  else:
    print("Invalid selection. Enter 1 or 2.")


if __name__ == "__main__":
  main()