# 🚀 Quick Start Guide - Library Management System

## Prerequisites Check ✅
- ✅ Python 3.9.6 is installed
- ✅ Virtual environment is created in `venv/`
- ✅ Dependencies are installed
- ✅ Environment file (.env) is configured
- ✅ Database schema fixed (SQLite compatibility)
- ✅ Template directory configured
- ✅ Missing templates created

## Step-by-Step Guide to Run the System

### 1. Activate Virtual Environment
```bash
source venv/bin/activate
```
You should see `(venv)` at the beginning of your terminal prompt.

### 2. Verify Installation
Check that everything is properly installed:
```bash
python --version  # Should show Python 3.9.6
pip list | grep Flask  # Should show Flask and related packages
```

### 3. Run the Application
```bash
python app.py
```

### 4. Access the Application
Open your web browser and go to:
```
http://localhost:5001
```

## 🔐 Default Login Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

⚠️ **Important**: Change this password immediately after first login!

## 🎯 What You Can Do

### As an Admin:
- Manage books (add, edit, delete)
- Manage users and their roles
- View loan statistics and reports
- Configure system settings
- Manage fines and payments

### As a Patron:
- Browse and search books
- Borrow and return books
- Renew loans
- Reserve unavailable books
- View loan history

### As a Librarian:
- All patron features
- Issue/return books for others
- Manage basic inventory
- Handle fines

## 🛑 Stopping the Application
To stop the server, press `Ctrl + C` in the terminal.

## 🔧 Troubleshooting

### If you get "command not found: python"
```bash
# Make sure the alias is active
source ~/.zshrc
```

### If the virtual environment is not activated
```bash
# Make sure you're in the project directory
cd /Users/cyver/library-management-system
source venv/bin/activate
```

### If you get database errors
The database will be created automatically on first run. If there are issues:
```bash
# Remove existing database and let it recreate
rm database/library.db
python app.py
```

### If you get port already in use
```bash
# Kill any process using port 5001
sudo lsof -ti:5001 | xargs kill -9
# The app is configured to run on port 5001 to avoid conflicts
```

## 📁 Key Files and Directories

```
library-management-system/
├── app.py              # Main application file (START HERE)
├── .env               # Configuration file
├── database/          # Database files
├── app/
│   ├── controllers/   # Web routes
│   ├── models/       # Database models
│   ├── services/     # Business logic
│   └── templates/    # HTML templates
├── public/           # CSS, JS, images
└── venv/            # Virtual environment
```

## 🚀 Next Steps

1. **First Login**: Use admin credentials to log in
2. **Change Password**: Go to profile settings and change the default password
3. **Add Books**: Start adding books to your library inventory
4. **Create Users**: Add librarians and patrons
5. **Explore Features**: Try borrowing, returning, and searching for books

## 💡 Tips

- The system automatically calculates fines for overdue books
- Books can be reserved when not available
- The dashboard shows recent activity and quick stats
- Search supports title, author, ISBN, and category filters
- Reports can be generated for inventory and loan statistics

---

**Need Help?** Check the main README.md file for detailed documentation.
