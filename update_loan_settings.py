#!/usr/bin/env python3
"""
Script to update loan duration settings in the database
"""

import sys
import os
import sqlite3

# Add the app directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

def update_loan_settings():
    """Update loan duration settings in the database"""
    db_path = 'library.db'
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        print("🔄 Updating loan duration settings...")
        
        # Update the max_loan_days setting from 14 to 7 days
        cursor.execute('''
            UPDATE system_settings 
            SET setting_value = '7', 
                description = 'Maximum number of days for a loan for basic users',
                last_updated = CURRENT_TIMESTAMP
            WHERE setting_key = 'max_loan_days'
        ''')
        
        # Check if the update was successful
        cursor.execute('SELECT setting_value FROM system_settings WHERE setting_key = "max_loan_days"')
        result = cursor.fetchone()
        
        if result and result[0] == '7':
            print("✅ Successfully updated max_loan_days to 7 days")
        else:
            print("❌ Failed to update max_loan_days setting")
            return False
        
        # Verify all current settings
        cursor.execute('SELECT setting_key, setting_value, description FROM system_settings')
        settings = cursor.fetchall()
        
        print("\n📋 Current System Settings:")
        for setting in settings:
            print(f"   • {setting[0]}: {setting[1]} - {setting[2]}")
        
        conn.commit()
        print("\n✅ Database updated successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error updating database: {str(e)}")
        return False
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    print("🚀 Library Management System - Loan Duration Update")
    print("=" * 50)
    
    success = update_loan_settings()
    
    if success:
        print("\n🎯 Loan duration has been updated to 7 days for basic users!")
        print("   • Admin/Librarian accounts: Flexible loan periods")
        print("   • Patron accounts: 7-day maximum loan period")
    else:
        print("\n❌ Failed to update loan duration settings.")
        sys.exit(1)
