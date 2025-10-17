from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('education/', views.education, name='education'),
    path('contact/', views.contact, name='contact'),
    
    # Blog URLs
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('blog/category/<str:category>/', views.blog_category, name='blog_category'),
    path('blog/search/', views.blog_search, name='blog_search'),
    
    # SEO URLs
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
]
