from django.core.management.base import BaseCommand
from django.http import HttpRequest
from django.utils import timezone
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Generate static SEO files (robots.txt and sitemap.xml)'

    def handle(self, *args, **options):
        self.stdout.write('Generating SEO files...')
        
        # Create static directory if it doesn't exist
        static_dir = os.path.join(settings.BASE_DIR, 'mtulisiapp', 'static')
        os.makedirs(static_dir, exist_ok=True)
        
        # Generate robots.txt
        robots_content = """User-agent: *
Allow: /

# Sitemap
Sitemap: https://mtulisi.pythonanywhere.com/sitemap.xml

# Crawl-delay for respectful crawling
Crawl-delay: 1

# Allow all major search engines
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Slurp
Allow: /

User-agent: DuckDuckBot
Allow: /

User-agent: Baiduspider
Allow: /

User-agent: YandexBot
Allow: /

User-agent: facebookexternalhit
Allow: /

User-agent: Twitterbot
Allow: /

User-agent: LinkedInBot
Allow: /

# Disallow admin and private areas
Disallow: /admin/
Disallow: /static/admin/
Disallow: /media/
Disallow: /api/
Disallow: /accounts/
Disallow: /__debug__/

# Allow important static files
Allow: /static/css/
Allow: /static/js/
Allow: /static/images/
Allow: /static/manifest.json
Allow: /static/sw.js

# Allow all pages
Allow: /about/
Allow: /portfolio/
Allow: /blog/
Allow: /contact/
Allow: /education/
Allow: /services/

# Host directive
Host: mtulisi.pythonanywhere.com
"""
        
        robots_path = os.path.join(static_dir, 'robots.txt')
        with open(robots_path, 'w', encoding='utf-8') as f:
            f.write(robots_content)
        
        self.stdout.write(f'Generated robots.txt at {robots_path}')
        
        # Generate sitemap.xml
        current_time = timezone.now().strftime('%Y-%m-%dT%H:%M:%S+00:00')
        
        sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9
        http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd">

    <!-- Home Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>1.0</priority>
    </url>

    <!-- About Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/about/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.9</priority>
    </url>

    <!-- Education Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/education/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>

    <!-- Portfolio Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/portfolio/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.9</priority>
    </url>

    <!-- Blog Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/blog/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>daily</changefreq>
        <priority>0.8</priority>
    </url>

    <!-- Contact Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/contact/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>

    <!-- Services Page -->
    <url>
        <loc>https://mtulisi.pythonanywhere.com/services/</loc>
        <lastmod>{current_time}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>

</urlset>"""
        
        sitemap_path = os.path.join(static_dir, 'sitemap.xml')
        with open(sitemap_path, 'w', encoding='utf-8') as f:
            f.write(sitemap_content)
        
        self.stdout.write(f'Generated sitemap.xml at {sitemap_path}')
        self.stdout.write(
            self.style.SUCCESS('Successfully generated SEO files!')
        )
