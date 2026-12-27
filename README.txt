╔══════════════════════════════════════════════════════════╗
║                   ReviewLense                           ║
║           Customer Product Review Analyzer              ║
║              Setup & Usage Guide                        ║
╚══════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 1 — Install Python Libraries
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Open terminal or Anaconda Prompt and run:

    pip install mysql-connector-python pymongo matplotlib


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 2 — Setup MySQL Database
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Open MySQL shell or MySQL Workbench
2. Copy and paste ALL contents of sql_setup.sql
3. Run it — you should see:
   "ReviewLense MySQL Setup Complete!"

This creates:
  - reviewlense_db database
  - admins table     (with 3 sample admins)
  - users table      (with 4 sample users)
  - products table   (with 7 sample products)


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 3 — Setup MongoDB
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Open MongoDB shell (mongosh)
2. Copy and paste ALL contents of mongo_setup.js
3. Run it — you should see:
   "ReviewLense MongoDB Setup Complete!"

This creates:
  - reviewlense_db database
  - reviews collection  (with 12 sample reviews)


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 4 — Set Your MySQL Password
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Open main.py in Spyder. Find this near the top:

    MYSQL_CONFIG = {
        "host":     "localhost",
        "user":     "root",
        "password": "",     ← PUT YOUR PASSWORD HERE
        "database": "reviewlense_db"
    }

Example:  password="1234"
If no password:  password=""


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  STEP 5 — Run the App
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Open main.py in Spyder → Press F5 (Run)

OR from terminal:
    python main.py


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  DEFAULT LOGIN CREDENTIALS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Username: admin       Password: admin123   (Super Admin)
  Username: sara        Password: sara123    (Admin)
  Username: usman       Password: usman123   (Admin)


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  FEATURES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔐 Login Screen
   Admin login with username + password (SHA-256 hashed)
   Tracks last login time in MySQL

📝 Signup (Create Admin Account)
   Any number of admins can register
   Validates username, email, password confirmation

🏠 Dashboard
   Live stats: users, products, reviews, avg rating, admins
   Recent reviews feed from MongoDB

📦 Products
   All products from MySQL with category, brand, price

👥 Users
   All reviewer users from MySQL

➕ Add User
   Register new users so they can submit reviews
   Instantly reflected in Add Review dropdown

⭐ Reviews
   All reviews from MongoDB
   Filter by star rating (1★ to 5★)

✍️ Add Review
   Pick product + user, set rating, write comment
   Auto-detects sentiment: POSITIVE / NEGATIVE / NEUTRAL

📊 Analytics (4 chart tabs)
   📋 Summary Table — avg rating, sentiment breakdown, verdict
   📊 Avg Ratings Bar — horizontal bar chart per product
   🥧 Sentiment Pie — overall positive/negative/neutral split
   📈 Reviews Trend — monthly bar + line combo chart

🔧 Manage Admins
   View all admin accounts with roles and last login


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  DATABASE STRUCTURE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

MySQL (reviewlense_db):
├── admins    (admin_id, fullname, username, email,
│              password[SHA256], role, created_at, last_login)
├── users     (user_id, username, fullname, email,
│              phone, city, created_at)
└── products  (product_id, product_name, category,
               brand, price, added_at)

MongoDB (reviewlense_db):
└── reviews   { product_id, product_name, user_id,
                username, rating, comment,
                sentiment, date }

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
