from django.core.management.base import BaseCommand
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Generate SEO files (robots.txt, sitemap.xml, browserconfig.xml)'

    def handle(self, *args, **options):
        # Generate robots.txt
        robots_content = """User-agent: *
Allow: /

# Sitemap
Sitemap: https://yourdomain.com/sitemap.xml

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
"""

        # Generate sitemap.xml
        sitemap_content = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9
        http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd">

    <!-- Home Page -->
    <url>
        <loc>https://yourdomain.com/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>weekly</changefreq>
        <priority>1.0</priority>
    </url>

    <!-- About Page -->
    <url>
        <loc>https://yourdomain.com/about/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.9</priority>
    </url>

    <!-- Education Page -->
    <url>
        <loc>https://yourdomain.com/education/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>

    <!-- Portfolio Page -->
    <url>
        <loc>https://yourdomain.com/portfolio/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.9</priority>
    </url>

    <!-- Blog Page -->
    <url>
        <loc>https://yourdomain.com/blog/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>daily</changefreq>
        <priority>0.8</priority>
    </url>

    <!-- Contact Page -->
    <url>
        <loc>https://yourdomain.com/contact/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>

    <!-- Services Page -->
    <url>
        <loc>https://yourdomain.com/services/</loc>
        <lastmod>2024-01-01T00:00:00+00:00</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>

</urlset>"""

        # Generate browserconfig.xml
        browserconfig_content = """<?xml version="1.0" encoding="utf-8"?>
<browserconfig>
    <msapplication>
        <tile>
            <square70x70logo src="/static/images/icon-96.png"/>
            <square150x150logo src="/static/images/icon-192.png"/>
            <square310x310logo src="/static/images/icon-512.png"/>
            <wide310x150logo src="/static/images/icon-192.png"/>
            <TileColor>#00ff88</TileColor>
        </tile>
    </msapplication>
</browserconfig>"""

        # Write files
        static_dir = os.path.join(settings.BASE_DIR, 'mtulisiapp', 'static')
        
        # Write robots.txt
        with open(os.path.join(static_dir, 'robots.txt'), 'w') as f:
            f.write(robots_content)
        
        # Write sitemap.xml
        with open(os.path.join(static_dir, 'sitemap.xml'), 'w') as f:
            f.write(sitemap_content)
        
        # Write browserconfig.xml
        with open(os.path.join(static_dir, 'browserconfig.xml'), 'w') as f:
            f.write(browserconfig_content)

        self.stdout.write(
            self.style.SUCCESS('Successfully generated SEO files!')
        )

