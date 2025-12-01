# Cox Analytico

Cox Analytico is a dynamic interactive landing page website developed using Django. This project aims to provide an engaging user experience with a modern design.

## Project Structure

```
CoxAnalytico
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── cox_analytico
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── landing
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── tests.py
│   ├── templates
│   │   └── landing
│   │       └── index.html
│   └── static
│       └── landing
│           ├── css
│           │   ├── styles.css
│           │   └── colors.css
│           ├── js
│           │   └── main.js
│           └── scss
│               └── _variables.scss
└── staticfiles
    ├── css
    └── js
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd CoxAnalytico
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```
   python manage.py migrate
   ```

5. **Run the development server:**
   ```
   python manage.py runserver
   ```

6. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:8000/`.

## Brand Colors

- Black: #000000
- White: #FFFFFF
- Purple: #800080

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for details.