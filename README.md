# Mtulisi Kurera - Portfolio Website

A professional portfolio website for Mtulisi Kurera, showcasing expertise in Business Analysis, Full Stack Development, and Digital Marketing.

## 🚀 Features

- **Responsive Design**: Mobile-first approach with modern UI/UX
- **SEO Optimized**: Complete SEO implementation for Zimbabwe market
- **PWA Ready**: Progressive Web App with offline capabilities
- **Performance Optimized**: GZip compression, caching, and optimized assets
- **Security**: HTTPS enforcement, security headers, and secure cookies

## 🛠️ Tech Stack

- **Backend**: Django 4.2+
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Deployment**: PythonAnywhere
- **SEO**: Dynamic sitemap, robots.txt, meta optimization

## 📁 Project Structure

```
mtulisi/
├── mtulisi/                 # Django project settings
│   ├── settings.py         # Development settings
│   ├── settings_production.py  # Production settings
│   └── urls.py
├── mtulisiapp/             # Main Django app
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # App URL patterns
│   ├── templates/           # HTML templates
│   └── static/              # Static files
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── env.example             # Environment variables template
```

## 🔧 Installation

### Prerequisites
- Python 3.8+
- pip
- Git

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/mtulisi-portfolio.git
   cd mtulisi-portfolio
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment setup**
   ```bash
   cp env.example .env
   # Edit .env with your actual values
   ```

5. **Database setup**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## 🌐 Deployment

### PythonAnywhere Deployment

1. **Upload your code** to PythonAnywhere
2. **Set environment variables** in your `.env` file
3. **Update WSGI configuration** to use `settings_production.py`
4. **Run deployment commands**:
   ```bash
   python manage.py collectstatic --noinput
   python manage.py createcachetable
   python manage.py migrate
   ```
5. **Enable HTTPS** in PythonAnywhere Web tab
6. **Reload your application**

### Environment Variables

Create a `.env` file with the following variables:

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=mtulisi.pythonanywhere.com,www.mtulisi.pythonanywhere.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
STATIC_ROOT=/home/mtulisi/mtulisi/staticfiles
```

## 📊 SEO Features

- **Dynamic Sitemap**: Auto-generated XML sitemap
- **Robots.txt**: Search engine crawling rules
- **Meta Optimization**: Complete meta tag optimization
- **Local SEO**: Zimbabwe/Harare market targeting
- **Performance**: GZip compression, caching, optimized assets

## 🔒 Security Features

- **HTTPS Enforcement**: Automatic HTTPS redirect
- **Security Headers**: HSTS, XSS protection, content type sniffing
- **Secure Cookies**: Session and CSRF cookies secured
- **Environment Variables**: Sensitive data in environment variables

## 📱 PWA Features

- **Offline Support**: Service worker for offline functionality
- **App Manifest**: Installable web app
- **Responsive Icons**: Multiple icon sizes for different devices
- **Microsoft Tiles**: Windows tile configuration

## 🎯 Local Market Optimization

- **Zimbabwe Focus**: Keywords and content optimized for Zimbabwe market
- **Harare Targeting**: Geographic meta tags for Harare
- **Local Keywords**: "Zimbabwe developer", "Harare business analyst"
- **Timezone**: Africa/Harare timezone configuration

## 📈 Performance

- **GZip Compression**: Automatic compression for faster loading
- **Database Caching**: Cached queries for better performance
- **Static File Optimization**: Optimized CSS, JS, and images
- **CDN Ready**: Static files served from CDN

## 🛠️ Development

### Management Commands

```bash
# Generate SEO files
python manage.py generate_seo_files

# Create cache table
python manage.py createcachetable

# Collect static files
python manage.py collectstatic
```

### Testing

```bash
# Run tests
python manage.py test

# Check for issues
python manage.py check --deploy
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Mtulisi Kurera**
- Business Analyst & Full Stack Developer
- Based in Harare, Zimbabwe
- Email: mkeeyse@gmail.com
- Website: https://mtulisi.pythonanywhere.com

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📞 Support

If you have any questions or need support, please contact:
- Email: mkeeyse@gmail.com
- Website: https://mtulisi.pythonanywhere.com
