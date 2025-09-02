# ShopHub - Django Ecommerce Website

A modern, feature-rich ecommerce website built with Django, featuring a beautiful UI and comprehensive functionality.

## Features

### Customer Features
- **User Authentication**: Register, login, and logout functionality
- **Product Browsing**: Browse products by category with detailed product pages
- **Search Functionality**: Search for products by name
- **Shopping Cart**: Add products to cart and manage quantities
- **Checkout Process**: Complete orders with shipping information
- **Responsive Design**: Modern, mobile-friendly interface

### Admin Features
- **Product Management**: Add, edit, and delete products
- **Category Management**: Organize products into categories
- **Order Management**: View and manage customer orders
- **User Management**: Manage customer accounts
- **Image Upload**: Upload product images

## Technology Stack

- **Backend**: Django 5.2.5
- **Database**: SQLite (can be easily changed to PostgreSQL/MySQL)
- **Frontend**: Bootstrap 5, Font Awesome
- **Image Handling**: Pillow
- **Forms**: Django Crispy Forms

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd ecom
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 6: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

### For Customers
1. **Register/Login**: Create an account or login to existing account
2. **Browse Products**: View products on the home page or by category
3. **Search**: Use the search functionality to find specific products
4. **Add to Cart**: Click "Add to Cart" on any product page
5. **Checkout**: Complete your order with shipping information

### For Administrators
1. **Access Admin Panel**: Go to `http://127.0.0.1:8000/admin/`
2. **Manage Categories**: Add product categories
3. **Manage Products**: Add, edit, or delete products with images
4. **View Orders**: Monitor customer orders and their status
5. **Manage Users**: Handle customer accounts

## Project Structure

```
ecom/
├── ecom/                 # Main project settings
│   ├── settings.py      # Django settings
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py          # WSGI configuration
├── store/               # Main app
│   ├── models.py        # Database models
│   ├── views.py         # View functions
│   ├── urls.py          # App URL patterns
│   ├── admin.py         # Admin interface configuration
│   └── templates/       # HTML templates
├── media/               # Uploaded files (product images)
├── static/              # Static files (CSS, JS, images)
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## Database Models

### Category
- name: Product category name

### Customer
- user: OneToOneField to Django User
- first_name: Customer's first name
- last_name: Customer's last name
- phone: Contact phone number
- email: Email address

### Product
- name: Product name
- price: Product price
- category: ForeignKey to Category
- description: Product description
- image: Product image

### Order
- product: ForeignKey to Product
- customer: ForeignKey to Customer
- quantity: Order quantity
- price: Order price
- address: Shipping address
- phone: Contact phone
- date: Order date
- status: Order completion status

## Customization

### Adding New Features
1. Create new models in `store/models.py`
2. Add corresponding views in `store/views.py`
3. Create templates in `store/templates/`
4. Update URL patterns in `store/urls.py`

### Styling
- Modify CSS in `base.html` template
- Add custom Bootstrap classes
- Include additional CSS/JS files as needed

### Database
- Change database settings in `ecom/settings.py`
- Run migrations after model changes

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For support and questions, please contact:
- Email: info@shophub.com
- Phone: +1 (555) 123-4567

## Acknowledgments

- Django Documentation
- Bootstrap Team
- Font Awesome
- All contributors and supporters
