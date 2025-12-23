# BlogHub - Professional Django Blog Platform

A modern, responsive blogging platform built with Django featuring user authentication, post management, comments, and a professional UI.

## Features

✨ **Core Features**
- User registration and authentication
- Create, read, update, and delete blog posts
- Comment system on posts
- Like/favorite posts
- Post categories
- Featured images for posts
- Responsive design for all devices

🎨 **Design**
- Professional dark theme with navy and red accents
- Sticky navigation bar
- Gradient headers and hero section
- Smooth animations and transitions
- Mobile-first responsive layout
- Font Awesome icons integration

## Tech Stack

- **Backend**: Django 5.2.7
- **Frontend**: HTML5, CSS3
- **Database**: SQLite3
- **Python**: 3.14
- **Icons**: Font Awesome 6.4.0

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. Clone the repository:
```bash
git clone https://github.com/yourusername/blogproject.git
cd blogproject
```

2. Create and activate virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Apply migrations:
```bash
python manage.py migrate
```

5. Create a superuser (admin account):
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Visit `http://localhost:8000` in your browser

## Project Structure

```
blogproject/
├── blog/
│   ├── migrations/
│   ├── templates/
│   │   ├── home.html
│   │   ├── create_post.html
│   │   ├── post_detail.html
│   │   ├── login.html
│   │   └── register.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
├── blogproject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── manage.py
├── db.sqlite3
└── README.md
```

## Usage

### Creating a Blog Post
1. Register or login to your account
2. Click the "Write" button in the navigation bar
3. Fill in the post title, content, category, and optional image
4. Click "Publish Post"

### Reading Posts
1. Browse posts on the home page
2. Click "Read More" on any post to view full details
3. Leave comments on posts you're interested in

### Admin Panel
Access the Django admin panel at `/admin/` with your superuser credentials to:
- Manage users
- Moderate posts and comments
- Manage categories
- View site analytics

## Models

### Post
- Title
- Content
- Author (User)
- Category
- Featured Image
- Created/Updated timestamps
- Like count
- Comment count

### Comment
- Content
- Author (User)
- Post (Foreign Key)
- Created timestamp

### Category
- Name
- Description

### Like
- User (Foreign Key)
- Post (Foreign Key)

## Customization

### Changing Colors
Edit the CSS color variables in `blog/templates/home.html`:
- Primary Navy: `#1a1a2e`
- Secondary Blue: `#0f3460`
- Accent Red: `#e94560`
- Background: `#f7f9fc`

### Adding Features
1. Update models in `blog/models.py`
2. Create migrations: `python manage.py makemigrations`
3. Apply migrations: `python manage.py migrate`
4. Update views in `blog/views.py`
5. Update templates in `blog/templates/`

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

## Acknowledgments

- Django documentation and community
- Font Awesome for icons
- Modern CSS practices and responsive design patterns

---

**Made with ❤️ using Django**
