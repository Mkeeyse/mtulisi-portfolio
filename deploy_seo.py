#!/usr/bin/env python
"""
SEO Deployment Script for Mtulisi's Website
Run this script after making changes to deploy SEO improvements
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def main():
    """Main deployment function"""
    print("🚀 Starting SEO deployment for Mtulisi's website...")
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mtulisi.settings')
    django.setup()
    
    try:
        # Create cache table for performance
        print("📊 Creating cache table for performance...")
        execute_from_command_line(['manage.py', 'createcachetable'])
        
        # Collect static files
        print("📁 Collecting static files...")
        execute_from_command_line(['manage.py', 'collectstatic', '--noinput'])
        
        # Generate SEO files
        print("🔍 Generating SEO files...")
        execute_from_command_line(['manage.py', 'generate_seo_files'])
        
        # Run migrations if any
        print("🗄️ Running database migrations...")
        execute_from_command_line(['manage.py', 'migrate'])
        
        print("✅ SEO deployment completed successfully!")
        print("\n📋 Next steps:")
        print("1. Go to PythonAnywhere Web tab")
        print("2. Enable 'Force HTTPS'")
        print("3. Click the green 'Reload' button")
        print("4. Test these URLs:")
        print("   - https://mtulisi.pythonanywhere.com/robots.txt")
        print("   - https://mtulisi.pythonanywhere.com/sitemap.xml")
        print("   - https://mtulisi.pythonanywhere.com/ (should redirect to HTTPS)")
        print("\n🎯 Submit to Google Search Console:")
        print("   - Go to https://search.google.com/search-console")
        print("   - Add property: https://mtulisi.pythonanywhere.com")
        print("   - Submit sitemap: https://mtulisi.pythonanywhere.com/sitemap.xml")
        
    except Exception as e:
        print(f"❌ Error during deployment: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
