import os
from syncbackup import SyncBackupClient

# Ultra-light 32-byte sync for mobile & web apps on slow/unstable networks
client = SyncBackupClient(api_key=os.getenv("SYNCBACKUP_KEY", ""))

def sync_user_data(slot: int, status_code: int):
    client.patch(slot, status_code)
    return client.read(slot)

if __name__ == "__main__":
    print("App state synced in 32 bytes:", sync_user_data(0, 200))
