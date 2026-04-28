from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "your_secret_key"

def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Register page
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db()
        conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return redirect('/login')
    return render_template('register.html')

# Login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password)).fetchone()
        if user:
            session['username'] = username
            return redirect('/')
        else:
            return "Invalid credentials"
    return render_template('login.html')

# Logout
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/')

# Add Place
@app.route('/add_place', methods=['GET', 'POST'])
def add_place():
    # your insert code here
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        location = request.form['location']
        image = request.form['image']
        type_ = request.form['type']

        conn = get_db()
        conn.execute(
            "INSERT INTO places (name, description, location, image, type) VALUES (?, ?, ?, ?, ?)",
            (name, description, location, image, type_)
        )
        conn.commit()
        conn.close()
        return redirect('/places')

    return render_template('add_place.html')
# Places page
@app.route('/places')
def places():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("SELECT * FROM places")
    places = cur.fetchall()

    conn.close()
    return render_template('places.html', places=places)


@app.route('/places/<type>')
def places_by_type(type):
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM places WHERE LOWER(type) LIKE LOWER(?)", ('%' + type + '%',))

    places = cur.fetchall()

    conn.close()
    return render_template('places.html', places=places)

@app.route('/add_review/<int:place_id>', methods=['POST'])
def add_review(place_id):
    username = request.form['username']
    comment = request.form['comment']
    rating = request.form['rating']

    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO reviews (place_id, username, comment, rating)
        VALUES (?, ?, ?, ?)
    """, (place_id, username, comment, rating))

    conn.commit()
    conn.close()

    return redirect('/places')


if __name__ == '__main__':
    app.run(debug=True)

