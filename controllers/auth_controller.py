import pandas as pd
import os

USERS_FILE = "data/users.csv"

# Ensure data folder exists
if not os.path.exists("data"):
    os.makedirs("data")

# Create users file if it doesn't exist
if not os.path.exists(USERS_FILE):
    pd.DataFrame(columns=["username","password"]).to_csv(USERS_FILE,index=False)

def authenticate(username, password):
    df = pd.read_csv(USERS_FILE)
    return not df[(df['username']==username) & (df['password']==password)].empty

def register_user(username, password):
    df = pd.read_csv(USERS_FILE)
    if username in df['username'].values:
        return False
    df = pd.concat([df, pd.DataFrame([{"username":username,"password":password}])], ignore_index=True)
    df.to_csv(USERS_FILE, index=False)
    return True

def get_user_history(username):
    history_file = f"data/{username}_history.csv"
    if os.path.exists(history_file):
        return pd.read_csv(history_file)
    else:
        return pd.DataFrame(columns=["text","predicted_sentiment","fine_grained_sentiment"])

def add_to_history(username, text, predicted, fine_grained):
    history_file = f"data/{username}_history.csv"
    df = get_user_history(username)
    df = pd.concat([df, pd.DataFrame([{
        "text":text,
        "predicted_sentiment":predicted,
        "fine_grained_sentiment":fine_grained
    }])], ignore_index=True)
    df.to_csv(history_file,index=False)
