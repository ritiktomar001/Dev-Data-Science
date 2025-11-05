from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from flask_migrate import Migrate  # ✅ Added
from models import db, Customer, Book

app = Flask(__name__)
app.secret_key = "supersecret123"

# ✅ Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://flask_user:flask_123@localhost/my_flask_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ✅ Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)  # ✅ Must come after app and db initialization

# ✅ Create tables if not exist
with app.app_context():
    db.create_all()

# ----------------- Decorators -----------------
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash("Login required!", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash("Login required!", "warning")
            return redirect(url_for('login'))
        user = Customer.query.get(session['user_id'])
        if user.role != "admin":
            flash("Access denied. Admins only.", "danger")
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated


# ----------------- Routes -----------------
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/sign_up", methods=["GET", "POST"])
def customer_reg():
    if request.method == 'POST':
        name = request.form['full-name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        gender = request.form['gender']
        phone = request.form['phone']

        if Customer.query.filter_by(email=email).first():
            flash("Email already exists!", "warning")
            return redirect(url_for('login'))

        user = Customer(name=name, email=email, password=password, gender=gender, phone=phone)
        db.session.add(user)
        db.session.commit()
        flash("Registration successful!", "success")
        return redirect(url_for('login'))

    return render_template("customer_reg.html")


@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = Customer.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['user'] = user.email
            flash("Login successful!", "success")
            return redirect(url_for('home'))
        else:
            flash("Invalid email or password", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out", "info")
    return redirect(url_for('login'))


# ----------------- Admin -----------------
@app.route("/admin/users")
@admin_required
def admin_users():
    users = Customer.query.all()
    return render_template("admin_users.html", users=users)


@app.route("/admin/delete-user/<int:id>")
@admin_required
def admin_delete_user(id):
    user = Customer.query.get(id)
    if user:
        db.session.delete(user)
        db.session.commit()
        flash("User deleted", "success")
    else:
        flash("User not found", "danger")
    return redirect(url_for('admin_users'))


@app.route("/update-customer/<int:id>", methods=["GET", "POST"])
@admin_required
def update_customer(id):
    customer = Customer.query.get(id)
    if not customer:
        flash("Customer not found", "danger")
        return redirect(url_for('admin_users'))
    if request.method == 'POST':
        customer.name = request.form['full-name']
        customer.email = request.form['email']
        customer.password = generate_password_hash(request.form['password'])
        customer.gender = request.form['gender']
        customer.phone = request.form['phone']
        db.session.commit()
        flash("Customer updated", "success")
        return redirect(url_for('admin_users'))
    return render_template("update_customer.html", customer=customer)


# ----------------- Books -----------------
@app.route("/my_books")
@login_required
def my_books():
    books = Book.query.filter_by(user_id=session['user_id']).all()
    return render_template("my_books.html", books=books)


@app.route("/create_book", methods=['GET', 'POST'])
@login_required
def create_book():
    if request.method == 'POST':
        book = Book(
            title=request.form['title'],
            author=request.form['author'],
            content=request.form['content'],
            user_id=session['user_id']
        )
        db.session.add(book)
        db.session.commit()
        flash("Book created!", "success")
        return redirect(url_for('my_books'))
    return render_template("create_book.html")


@app.route("/books")
def books():
    all_books = Book.query.all()
    return render_template("books.html", books=all_books)
@app.route("/admin_user")
def Admin_user():
    return render_template("admin_user.html")



# ----------------- Run -----------------
if __name__ == "__main__":
    app.run(debug=True)
