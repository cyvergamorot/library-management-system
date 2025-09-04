#!/bin/bash

# Library Management System - Easy Deployment Script
# This script helps you deploy to Railway quickly

echo "🚀 Library Management System Deployment Script"
echo "============================================="

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📝 Initializing git repository..."
    git init
    echo "# Library Management System" > README.md
    echo "A comprehensive library management system built with Flask." >> README.md
    echo "" >> README.md
    echo "## Quick Start" >> README.md
    echo "See DEPLOYMENT.md for deployment instructions." >> README.md
fi

# Add files to git
echo "📁 Adding files to git..."
git add .

# Commit changes
echo "💾 Committing changes..."
if git diff --staged --quiet; then
    echo "No changes to commit."
else
    git commit -m "Deploy library management system"
fi

# Check if Railway CLI is installed
if command -v railway &> /dev/null; then
    echo "🚂 Railway CLI found!"
    echo "Do you want to deploy to Railway now? (y/n)"
    read -r response
    
    if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
        echo "🚀 Deploying to Railway..."
        railway login
        railway up
        echo ""
        echo "✅ Deployment complete!"
        echo "📋 Don't forget to set these environment variables in Railway dashboard:"
        echo "   - FLASK_ENV=production"
        echo "   - SECRET_KEY=your-super-secret-key"
        echo "   - ADMIN_EMAIL=your-admin@email.com"
        echo "   - LIBRARY_NAME=Your Library Name"
        echo ""
        echo "🎉 Your app will be live once you set the environment variables!"
    fi
else
    echo "⚠️  Railway CLI not found."
    echo "📥 Install it with: npm install -g @railway/cli"
    echo "🔗 Or deploy manually at: https://railway.app"
    echo ""
    echo "📋 Your repository is ready for deployment!"
fi

echo ""
echo "📖 For detailed deployment instructions, see DEPLOYMENT.md"
echo "🎯 Thank you for using the Library Management System!"
