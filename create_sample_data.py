#!/usr/bin/env python
"""Create sample data for the blog"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blogproject.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Category, Post

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("✅ Superuser created: admin / admin123")
else:
    print("✅ Superuser already exists")

# Create categories
tech, _ = Category.objects.get_or_create(name='Technology')
lifestyle, _ = Category.objects.get_or_create(name='Lifestyle')
travel, _ = Category.objects.get_or_create(name='Travel')
print("✅ Categories ready")

# Get admin user
admin_user = User.objects.get(username='admin')

# Create sample posts
posts_data = [
    {
        'title': 'Getting Started with Django',
        'content': 'Django is a powerful and flexible web framework for Python. It follows the Model-View-Template (MVT) architecture and makes web development faster and easier. In this post, we\'ll explore the basics of Django and how to get started with your first project. Django comes with built-in features like an ORM, admin panel, authentication system, and much more.',
        'category': tech
    },
    {
        'title': 'Top 10 Travel Destinations for 2025',
        'content': 'Planning your next adventure? Here are the top 10 destinations you must visit in 2025. From the beaches of Bali to the mountains of Switzerland, each destination offers unique experiences and unforgettable memories. Whether you\'re a beach lover, mountain enthusiast, or culture explorer, there\'s something for everyone. Start planning your trip today!',
        'category': travel
    },
    {
        'title': 'Healthy Living Tips for Beginners',
        'content': 'Starting a healthy lifestyle doesn\'t have to be complicated. Here are some simple tips to help you get started: 1. Drink plenty of water, 2. Exercise regularly, 3. Eat balanced meals, 4. Get enough sleep, 5. Manage stress. Remember, small changes lead to big results. Be patient with yourself and celebrate every milestone!',
        'category': lifestyle
    },
    {
        'title': 'Python Best Practices for Clean Code',
        'content': 'Writing clean code is essential for any programmer. Python has some great conventions (PEP 8) that help make code more readable and maintainable. In this article, we discuss naming conventions, code organization, documentation, and testing. Following these practices will make your code more professional and easier to maintain.',
        'category': tech
    }
]

for post_data in posts_data:
    post, created = Post.objects.get_or_create(
        title=post_data['title'],
        defaults={
            'author': admin_user,
            'content': post_data['content'],
            'category': post_data['category']
        }
    )
    if created:
        print(f"✅ Created: {post.title}")

print("\n✅ All sample data ready! Visit http://127.0.0.1:8000/")
