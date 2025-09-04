# Library Management System - Deployment Guide

This guide provides multiple deployment options for the Library Management System.

## 🚀 Quick Deployment Options

### Option 1: Railway (Recommended - Free Tier Available)

Railway is a modern deployment platform that's perfect for Flask applications.

1. **Prepare your repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Deploy to Railway:**
   - Go to [railway.app](https://railway.app)
   - Click "Start a New Project" → "Deploy from GitHub repo"
   - Connect your repository
   - Railway will automatically detect the Python app

3. **Set environment variables in Railway dashboard:**
   ```
   FLASK_ENV=production
   SECRET_KEY=your-super-secret-key-here
   DATABASE_URL=postgresql://... (Railway provides this)
   ADMIN_EMAIL=your-admin@email.com
   LIBRARY_NAME=Your Library Name
   ```

4. **Your app will be live at:** `https://your-app-name.up.railway.app`

### Option 2: Heroku

1. **Install Heroku CLI and login:**
   ```bash
   heroku login
   ```

2. **Create Heroku app:**
   ```bash
   heroku create your-library-app
   ```

3. **Set environment variables:**
   ```bash
   heroku config:set FLASK_ENV=production
   heroku config:set SECRET_KEY=your-super-secret-key-here
   heroku config:set ADMIN_EMAIL=your-admin@email.com
   ```

4. **Add PostgreSQL database:**
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

5. **Deploy:**
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

### Option 3: Docker Deployment

1. **Build Docker image:**
   ```bash
   docker build -t library-management .
   ```

2. **Run with Docker Compose:**
   ```bash
   # Edit docker-compose.yml with your settings
   docker-compose up -d
   ```

3. **Or run standalone:**
   ```bash
   docker run -p 5000:5000 \
     -e SECRET_KEY=your-secret-key \
     -e FLASK_ENV=production \
     library-management
   ```

### Option 4: DigitalOcean App Platform

1. **Fork this repository to your GitHub**

2. **Go to DigitalOcean App Platform:**
   - Create new app from GitHub repository
   - Select Python as the environment
   - Set build command: `pip install -r requirements.txt`
   - Set run command: `gunicorn --bind 0.0.0.0:8080 app:app`

3. **Add environment variables in DO dashboard**

## 🔧 Environment Configuration

### Required Environment Variables

Create a `.env` file (or set in your platform's dashboard):

```bash
# Essential Configuration
SECRET_KEY=your-super-secret-key-change-this
FLASK_ENV=production
DATABASE_URL=your-database-connection-string

# Library Configuration  
LIBRARY_NAME=Your Library Name
ADMIN_EMAIL=admin@yourlibrary.com
LIBRARY_ADDRESS=123 Your Street, City, State 12345
LIBRARY_PHONE=(555) 123-4567

# Optional Email Configuration
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Database Setup

The system supports both SQLite (development) and PostgreSQL (production):

**For SQLite (simple setup):**
```bash
DATABASE_URL=sqlite:///library.db
```

**For PostgreSQL (recommended for production):**
```bash
DATABASE_URL=postgresql://username:password@hostname:5432/database_name
```

## 🔐 Security Checklist

Before deploying to production:

- [ ] Set a strong, unique `SECRET_KEY`
- [ ] Use PostgreSQL instead of SQLite for production
- [ ] Enable HTTPS on your domain
- [ ] Set `FLASK_ENV=production`
- [ ] Configure email settings for notifications
- [ ] Review and set appropriate rate limiting
- [ ] Ensure all sensitive data is in environment variables

## 📊 Database Migration

The system automatically creates database tables on first run. For existing deployments:

1. **Backup your database** (important!)
2. **Deploy the new version**
3. **The system will auto-migrate on startup**

## 🎯 Post-Deployment Setup

1. **Access your deployed app**
2. **Create admin account:**
   - Go to `/auth/register`
   - Register with the email you set in `ADMIN_EMAIL`
   - This account will have admin privileges

3. **Configure library settings:**
   - Login as admin
   - Go to Admin Dashboard
   - Add your first books and categories

## 🔍 Monitoring & Logs

### Railway
- View logs in Railway dashboard
- Monitor resource usage
- Set up custom domains

### Heroku  
```bash
heroku logs --tail
heroku ps
```

### Docker
```bash
docker logs container-name
docker stats
```

## 🚨 Troubleshooting

### Common Issues:

**App won't start:**
- Check `SECRET_KEY` is set
- Verify database connection string
- Check logs for specific errors

**Database errors:**
- Ensure PostgreSQL is running (for production)
- Check DATABASE_URL format
- Verify database permissions

**Static files not loading:**
- Ensure `static_url_path` is configured
- Check file permissions
- Verify deployment includes `/public` folder

### Getting Help:

1. Check application logs first
2. Verify all environment variables are set
3. Test locally with production settings
4. Check platform-specific documentation

## 🎉 Success!

Your Library Management System should now be live and accessible to users. The system includes:

- ✅ User authentication and authorization
- ✅ Book catalog management  
- ✅ Loan tracking and renewals
- ✅ Admin dashboard and user management
- ✅ Search and filtering
- ✅ Responsive design
- ✅ Security features and rate limiting

Enjoy your deployed library management system!
