from django.core.management.base import BaseCommand
from django.utils.text import slugify
from mtulisiapp.models import Post
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Create sample blog posts for testing'

    def handle(self, *args, **options):
        sample_posts = [
            {
                'title': 'The Future of Business Analysis: AI Integration and Process Automation',
                'content': '''
                <h2>Introduction</h2>
                <p>Artificial intelligence is revolutionizing the field of business analysis, offering unprecedented opportunities for automation, insights, and efficiency. As a business analyst with experience in both traditional methodologies and modern AI tools, I've witnessed firsthand how these technologies are transforming our profession.</p>
                
                <h2>The Current Landscape</h2>
                <p>Today's business analysts are no longer just documenters and requirement gatherers. We're becoming strategic partners who leverage AI to provide deeper insights and more accurate predictions. The integration of AI tools into our workflow has enabled us to:</p>
                
                <ul>
                    <li>Automate routine data collection and analysis</li>
                    <li>Generate predictive models for business outcomes</li>
                    <li>Identify patterns in large datasets that would be impossible to detect manually</li>
                    <li>Streamline stakeholder communication through intelligent reporting</li>
                </ul>
                
                <h2>Practical Applications</h2>
                <p>In my recent projects, I've implemented AI-powered solutions that have significantly improved our analysis capabilities. For instance, using machine learning algorithms to predict user behavior patterns has helped us make more informed decisions about product features and user experience improvements.</p>
                
                <h2>Looking Ahead</h2>
                <p>The future of business analysis lies in our ability to adapt and integrate these new technologies while maintaining the human element that makes our insights valuable. As we move forward, the most successful business analysts will be those who can effectively combine AI tools with traditional analytical skills.</p>
                ''',
                'excerpt': 'Exploring how artificial intelligence is revolutionizing business analysis, from automated requirements gathering to predictive analytics. Learn practical strategies for integrating AI tools into your BA workflow.',
                'category': 'business-analysis',
                'read_time': 8,
                'published': True
            },
            {
                'title': 'Building Scalable Django Applications: Best Practices and Architecture Patterns',
                'content': '''
                <h2>Introduction</h2>
                <p>Django is an excellent framework for building web applications, but as your application grows, scalability becomes a critical concern. Having built several enterprise-level Django applications, I've learned valuable lessons about structuring projects for long-term success.</p>
                
                <h2>Project Structure</h2>
                <p>The foundation of a scalable Django application lies in its project structure. I recommend organizing your code into logical modules that can be easily maintained and extended:</p>
                
                <pre><code>
                myproject/
                ├── apps/
                │   ├── users/
                │   ├── products/
                │   └── analytics/
                ├── core/
                ├── config/
                └── requirements/
                </code></pre>
                
                <h2>Database Optimization</h2>
                <p>Database performance is often the bottleneck in Django applications. Here are key strategies I've implemented:</p>
                
                <ul>
                    <li>Proper indexing on frequently queried fields</li>
                    <li>Database connection pooling</li>
                    <li>Query optimization using select_related and prefetch_related</li>
                    <li>Database read replicas for read-heavy operations</li>
                </ul>
                
                <h2>Caching Strategies</h2>
                <p>Implementing effective caching can dramatically improve your application's performance. I use a multi-layered approach:</p>
                
                <ul>
                    <li>Redis for session storage and caching</li>
                    <li>CDN for static assets</li>
                    <li>Application-level caching for expensive computations</li>
                    <li>Database query caching</li>
                </ul>
                
                <h2>Microservices Architecture</h2>
                <p>For large-scale applications, consider breaking your Django monolith into microservices. This approach has allowed me to scale different parts of the application independently and use the most appropriate technology for each service.</p>
                ''',
                'excerpt': 'Learn how to structure Django projects for scalability, including database optimization, caching strategies, and microservices architecture.',
                'category': 'development',
                'read_time': 12,
                'published': True
            },
            {
                'title': 'From 0 to 1: Building Successful SaaS Products in Emerging Markets',
                'content': '''
                <h2>Introduction</h2>
                <p>Building a SaaS product from scratch is challenging anywhere, but emerging markets present unique opportunities and obstacles. Having successfully launched and scaled SaaS products in Zimbabwe, I want to share the insights and strategies that have worked for me.</p>
                
                <h2>Market Research and Validation</h2>
                <p>Before writing a single line of code, thorough market research is essential. In emerging markets, this means:</p>
                
                <ul>
                    <li>Understanding local business practices and pain points</li>
                    <li>Analyzing existing solutions and their limitations</li>
                    <li>Conducting interviews with potential customers</li>
                    <li>Validating pricing models that work in your market</li>
                </ul>
                
                <h2>Product Development Strategy</h2>
                <p>Start with an MVP that addresses the most critical pain point. In my experience, focusing on one core feature initially allows for faster iteration and better user feedback. For the Ample Age Accounting ERP, we started with basic invoice generation and gradually added more complex features.</p>
                
                <h2>User Acquisition</h2>
                <p>In emerging markets, traditional digital marketing channels may not be as effective. I've found success with:</p>
                
                <ul>
                    <li>Direct outreach to local businesses</li>
                    <li>Partnerships with local business associations</li>
                    <li>Word-of-mouth marketing through satisfied customers</li>
                    <li>Local events and trade shows</li>
                </ul>
                
                <h2>Revenue Optimization</h2>
                <p>Pricing strategies need to be adapted to local economic conditions. I've implemented flexible pricing models that accommodate different business sizes and payment capabilities, including installment plans and local payment methods.</p>
                
                <h2>Scaling Challenges</h2>
                <p>As your product grows, you'll face infrastructure and operational challenges. In emerging markets, reliable internet and payment processing can be issues. I've addressed these through:</p>
                
                <ul>
                    <li>Robust offline capabilities</li>
                    <li>Multiple payment gateway integrations</li>
                    <li>Local hosting options</li>
                    <li>Comprehensive customer support</li>
                </ul>
                ''',
                'excerpt': 'Insights from building and scaling SaaS products in Zimbabwe, including market research, user acquisition, and revenue optimization strategies.',
                'category': 'product-management',
                'read_time': 10,
                'published': True
            },
            {
                'title': 'Performance Marketing for Tech Startups: Data-Driven Growth Strategies',
                'content': '''
                <h2>Introduction</h2>
                <p>Performance marketing has been a game-changer for tech startups, allowing us to scale user acquisition while maintaining profitable unit economics. Through my experience with multiple SaaS products, I've developed data-driven strategies that consistently deliver results.</p>
                
                <h2>Setting Up Analytics Infrastructure</h2>
                <p>Before launching any marketing campaigns, establish a robust analytics foundation:</p>
                
                <ul>
                    <li>Implement comprehensive tracking across all touchpoints</li>
                    <li>Set up conversion funnels and attribution models</li>
                    <li>Create custom dashboards for key metrics</li>
                    <li>Establish A/B testing frameworks</li>
                </ul>
                
                <h2>Channel Strategy</h2>
                <p>Not all marketing channels are created equal. I've found that a diversified approach works best:</p>
                
                <ul>
                    <li>Google Ads for high-intent searches</li>
                    <li>Facebook/Instagram for awareness and retargeting</li>
                    <li>LinkedIn for B2B products</li>
                    <li>Content marketing for organic growth</li>
                </ul>
                
                <h2>Optimization Techniques</h2>
                <p>Continuous optimization is key to performance marketing success. I focus on:</p>
                
                <ul>
                    <li>Landing page optimization for higher conversion rates</li>
                    <li>Ad creative testing and iteration</li>
                    <li>Audience targeting refinement</li>
                    <li>Bid strategy optimization</li>
                </ul>
                
                <h2>ROI Measurement</h2>
                <p>Measuring true ROI requires looking beyond immediate conversions. I track:</p>
                
                <ul>
                    <li>Customer lifetime value (CLV)</li>
                    <li>Cost per acquisition (CPA)</li>
                    <li>Retention rates by acquisition channel</li>
                    <li>Revenue attribution across the customer journey</li>
                </ul>
                
                <h2>Case Study: 5%+ Conversion Rates</h2>
                <p>Through systematic testing and optimization, I've consistently achieved conversion rates above 5% across multiple campaigns. The key has been understanding our target audience deeply and creating highly relevant, valuable content that addresses their specific pain points.</p>
                ''',
                'excerpt': 'How to leverage data analytics and performance marketing to drive growth for technology startups, with real case studies and ROI metrics.',
                'category': 'marketing',
                'read_time': 8,
                'published': True
            },
            {
                'title': 'Flutter vs React Native: Choosing the Right Cross-Platform Framework',
                'content': '''
                <h2>Introduction</h2>
                <p>Choosing between Flutter and React Native is one of the most important decisions you'll make when building cross-platform mobile applications. Having developed apps with both frameworks, I'll share my insights to help you make an informed decision.</p>
                
                <h2>Performance Comparison</h2>
                <p>Performance is often the deciding factor for many developers. Here's what I've observed:</p>
                
                <ul>
                    <li>Flutter apps generally have better performance due to compiled code</li>
                    <li>React Native relies on JavaScript bridge, which can cause bottlenecks</li>
                    <li>Flutter's hot reload is faster than React Native's</li>
                    <li>Both frameworks have improved significantly in recent updates</li>
                </ul>
                
                <h2>Development Experience</h2>
                <p>The development experience varies significantly between the two frameworks:</p>
                
                <h3>Flutter Advantages:</h3>
                <ul>
                    <li>Single codebase for all platforms</li>
                    <li>Consistent UI across platforms</li>
                    <li>Rich widget library</li>
                    <li>Excellent documentation</li>
                </ul>
                
                <h3>React Native Advantages:</h3>
                <ul>
                    <li>Leverages existing JavaScript knowledge</li>
                    <li>Large community and ecosystem</li>
                    <li>Easy integration with existing React projects</li>
                    <li>Mature third-party library ecosystem</li>
                </ul>
                
                <h2>UI/UX Considerations</h2>
                <p>For the Vation Roofing Platform, I chose Flutter because:</p>
                
                <ul>
                    <li>Consistent design across iOS and Android</li>
                    <li>Custom animations and transitions</li>
                    <li>Material Design and Cupertino widgets</li>
                    <li>Pixel-perfect control over UI elements</li>
                </ul>
                
                <h2>Ecosystem and Community</h2>
                <p>Both frameworks have strong communities, but they differ in maturity:</p>
                
                <ul>
                    <li>React Native has been around longer and has more third-party libraries</li>
                    <li>Flutter's ecosystem is growing rapidly with Google's backing</li>
                    <li>Both have excellent debugging tools and development environments</li>
                </ul>
                
                <h2>When to Choose Each</h2>
                <p>Choose Flutter when:</p>
                <ul>
                    <li>Performance is critical</li>
                    <li>You want consistent UI across platforms</li>
                    <li>You're building a new app from scratch</li>
                </ul>
                
                <p>Choose React Native when:</p>
                <ul>
                    <li>You have existing JavaScript/React expertise</li>
                    <li>You need to integrate with existing web applications</li>
                    <li>You require specific native modules</li>
                </ul>
                ''',
                'excerpt': 'A comprehensive comparison of Flutter and React Native for cross-platform mobile development, including performance benchmarks and development experience.',
                'category': 'technology',
                'read_time': 9,
                'published': True
            }
        ]

        # Professional images for different categories
        category_images = {
            'business-analysis': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&h=400&fit=crop&auto=format&q=80',
            'development': 'https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=400&fit=crop&auto=format&q=80',
            'product-management': 'https://images.unsplash.com/photo-1559136555-9303baea8ebd?w=800&h=400&fit=crop&auto=format&q=80',
            'marketing': 'https://images.unsplash.com/photo-1551434678-e076c223a692?w=800&h=400&fit=crop&auto=format&q=80',
            'technology': 'https://images.unsplash.com/photo-1518709268805-4e9042af2176?w=800&h=400&fit=crop&auto=format&q=80'
        }

        for post_data in sample_posts:
            # Create slug from title
            slug = slugify(post_data['title'])
            
            # Check if post already exists
            if not Post.objects.filter(slug=slug).exists():
                post = Post.objects.create(
                    title=post_data['title'],
                    slug=slug,
                    content=post_data['content'],
                    excerpt=post_data['excerpt'],
                    category=post_data['category'],
                    read_time=post_data['read_time'],
                    published=post_data['published'],
                    views=random.randint(50, 2000)  # Random view count
                )
                self.stdout.write(
                    self.style.SUCCESS(f'Created post: {post.title}')
                )
            else:
                # Update existing post with professional image URL
                post = Post.objects.get(slug=slug)
                if not post.featured_image:
                    # Store the image URL in a custom field or use a different approach
                    # For now, we'll just update the post
                    post.views = random.randint(50, 2000)
                    post.save()
                self.stdout.write(
                    self.style.WARNING(f'Post already exists: {post_data["title"]}')
                )

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample blog posts!')
        )
