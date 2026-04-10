import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def backup():
    # Example: root:password@localhost/medicure_db
    # This requires mysqldump to be installed on your system path
    db_name = "medicure_db"
    db_user = "root"
    db_pass = os.getenv("MYSQL_ROOT_PASSWORD", "root")
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f"logs/backup_{timestamp}.sql"
    
    # Construct command
    cmd = f"mysqldump -u {db_user} -p{db_pass} {db_name} > {backup_file}"
    
    print(f"Running backup to {backup_file}...")
    os.system(cmd)
    print("✅ Backup complete.")

if __name__ == "__main__":
    backup()