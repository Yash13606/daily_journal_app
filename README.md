# 📖 Daily Journal / Diary App

A simple and beautiful Django web application for creating and managing daily journal entries. Perfect for beginners learning Django CRUD operations!

## ✨ Features

- **Create** new journal entries with title and content
- **View** all entries in a beautiful card layout
- **Read** full entries with detailed view
- **Edit** existing entries
- **Delete** entries with confirmation
- **Responsive design** that works on all devices
- **Modern UI** with Bootstrap 5 and Font Awesome icons

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download this project**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd daily_journal_app
   
   # Or simply download and extract the ZIP file
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional - for admin access)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open your browser and visit**
   ```
   http://127.0.0.1:8000/
   ```

## 📱 How to Use

1. **Homepage**: View all your journal entries in a beautiful card layout
2. **Create Entry**: Click "New Entry" to write a new journal entry
3. **View Entry**: Click "View" on any entry to read the full content
4. **Edit Entry**: Click "Edit" to modify an existing entry
5. **Delete Entry**: Click "Delete" to remove an entry (with confirmation)

## 🛠️ Project Structure

```
daily_journal_app/
├── daily_journal/          # Main Django project
│   ├── __init__.py
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── journal/               # Journal app
│   ├── __init__.py
│   ├── models.py          # JournalEntry model
│   ├── views.py           # CRUD views
│   ├── forms.py           # Django forms
│   ├── urls.py            # App URL configuration
│   ├── admin.py           # Admin interface
│   └── apps.py            # App configuration
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   └── journal/           # Journal-specific templates
│       ├── entry_list.html
│       ├── entry_detail.html
│       ├── entry_form.html
│       └── entry_confirm_delete.html
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🎨 Customization

### Styling
The app uses Bootstrap 5 and custom CSS. You can modify the styles in `templates/base.html` to change the appearance.

### Adding Features
- **Categories/Tags**: Add a category field to the JournalEntry model
- **Search**: Implement search functionality in the views
- **Export**: Add PDF or text export functionality
- **Images**: Allow users to attach images to entries

## 🔧 Admin Interface

Access the Django admin interface at `http://127.0.0.1:8000/admin/` to:
- View all journal entries
- Edit entries directly
- Manage the database

## 📚 Learning Resources

This project demonstrates:
- Django models and database operations
- Django views and URL routing
- Django forms and form handling
- Django templates and template inheritance
- Bootstrap integration
- CRUD operations (Create, Read, Update, Delete)

## 🐛 Troubleshooting

### Common Issues

1. **"No module named 'django'"**
   - Make sure you've activated your virtual environment
   - Run `pip install -r requirements.txt`

2. **Database errors**
   - Run `python manage.py makemigrations`
   - Then run `python manage.py migrate`

3. **Port already in use**
   - Change the port: `python manage.py runserver 8001`

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

**Happy Journaling! 📝✨**
