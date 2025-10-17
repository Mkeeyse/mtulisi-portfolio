from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils import timezone
from .models import Project, Post, Service, Tag

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'project_detail.html', {'project': project})

def education(request):
    return render(request, 'education.html')

def portfolio(request):
    return render(request, 'portfolio.html')

def contact(request):
    # Implement contact form handling if needed
    return render(request, 'contact.html')

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            # Send email (example using Django's send_mail)
            send_mail(
                f'Message from {name}: {subject}',
                message,
                email,
                [settings.DEFAULT_FROM_EMAIL],  # Your email or an admin email
                fail_silently=False,
            )

            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')  # Redirect to the same page to show the success message
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})

# Blog Views
def blog(request):
    """Blog listing view with pagination and filtering"""
    posts = Post.objects.filter(published=True).order_by('-created_at')
    
    # Category filtering
    category = request.GET.get('category')
    if category:
        posts = posts.filter(category=category)
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | 
            Q(content__icontains=search_query) |
            Q(excerpt__icontains=search_query)
        )
    
    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(posts, 6)  # 6 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get categories for sidebar
    categories = Post.objects.values_list('category', flat=True).distinct()
    
    # Get popular posts
    popular_posts = Post.objects.filter(published=True).order_by('-views')[:3]
    
    context = {
        'posts': page_obj,
        'categories': categories,
        'popular_posts': popular_posts,
        'current_category': category,
        'search_query': search_query,
    }
    
    return render(request, 'blog.html', context)

def robots_txt(request):
    """Serve robots.txt file"""
    content = f"""User-agent: *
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
    return HttpResponse(content, content_type='text/plain')

def sitemap_xml(request):
    """Generate dynamic sitemap.xml"""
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
    
    return HttpResponse(sitemap_content, content_type='application/xml')

def blog_detail(request, slug):
    """Individual blog post detail view"""
    post = get_object_or_404(Post, slug=slug, published=True)
    
    # Increment view count
    post.views += 1
    post.save()
    
    # Get related posts
    related_posts = Post.objects.filter(
        published=True,
        category=post.category
    ).exclude(id=post.id)[:3]
    
    # Get recent posts
    recent_posts = Post.objects.filter(published=True).exclude(id=post.id)[:5]
    
    context = {
        'post': post,
        'related_posts': related_posts,
        'recent_posts': recent_posts,
    }
    
    return render(request, 'blog_detail.html', context)

def blog_category(request, category):
    """Blog posts filtered by category"""
    posts = Post.objects.filter(
        published=True, 
        category=category
    ).order_by('-created_at')
    
    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get categories for sidebar
    categories = Post.objects.values_list('category', flat=True).distinct()
    
    context = {
        'posts': page_obj,
        'categories': categories,
        'current_category': category,
    }
    
    return render(request, 'blog.html', context)

def blog_search(request):
    """Blog search functionality"""
    search_query = request.GET.get('q', '')
    posts = Post.objects.none()
    
    if search_query:
        posts = Post.objects.filter(
            published=True
        ).filter(
            Q(title__icontains=search_query) | 
            Q(content__icontains=search_query) |
            Q(excerpt__icontains=search_query)
        ).distinct().order_by('-created_at')
    
    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'posts': page_obj,
        'search_query': search_query,
        'results_count': posts.count(),
    }
    
    return render(request, 'blog.html', context)