import os
import sys
from app import create_app, db
from dotenv import load_dotenv

# Force the terminal to use UTF-8 (this helps with special characters)
if sys.platform == "win32":
    os.system('chcp 65001')

# 1. Load the .env file
load_dotenv()

# 2. Create the App
app = create_app(os.getenv('FLASK_CONFIG') or 'development')

if __name__ == '__main__':
    # 3. Create Database Tables automatically
    with app.app_context():
        db.create_all()
        # No emojis here to prevent Windows terminal crashes
        print("SUCCESS: Database tables checked and created in MySQL!")

    # 4. Start the Web Server
    print("MediCure is starting... Click the link below:")
    app.run(debug=True, port=5000)