from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User
from config import Config
import time

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    return render_template('landing.html', get_user=current_user)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        logout_user()

    error = None
    if request.method == 'POST':
        if User.query.filter_by(username=request.form['username']).first():
            error = "Username already taken."
        elif User.query.filter_by(email=request.form['email']).first():
            error = "Email already used."
        else:
            user = User(
                username=request.form['username'],
                email=request.form['email'],
                password=request.form['password'],
                role='user',
                note='empty...'
            )
            db.session.add(user)
            db.session.commit()
            return redirect(url_for('login'))

    return render_template('register.html', error=error)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        logout_user()
    error = None
    if request.method == 'POST':
        user = User.query.filter_by(
            username=request.form['username'],
            password=request.form['password']
        ).first()
        if user:
            login_user(user)
            return redirect(url_for('index'))
        error = "Invalid username or password."
    return render_template('login.html', error=error)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# IDOR: No Ownership Check
@app.route('/users/profile/<int:user_id>')
@login_required
def user_profile(user_id):
    user = User.query.get_or_404(user_id)
    return render_template('profile.html', user=user, get_user=current_user)

def create_tables():
    for _ in range(10):
        try:
            db.create_all()
            if not User.query.filter_by(username='superuser').first():
                db.session.add(User(username='superuser', email='admin@company.co.id', password='P@ssw0rd', role='admin', note='Flag-nya di user lain?'))
                db.session.add(User(username='frengki', email='frengki@company.co.id', password='satu23456', role='user', note='Hampir dapat! Semangat!'))
                db.session.add(User(username='modz', email='modz@company.co.id', password='satu23456', role='moderator', note='Masih kurang beruntung!'))
                db.session.add(User(username='andi', email='andi@company.co.id', password='test1234', role='user', note = f'FLAG: OJKIHT{{BrOKen_Access_Control_09c3f7458d}}'))
                db.session.add(User(username='budi', email='budi@company.co.id', password='passBudi', role='user', note='Some days I love my job, some days I just survive.'))
                db.session.add(User(username='citra', email='citra@company.co.id', password='citraPwd!', role='user', note='Numbers and balance sheets are my passion.'))
                db.session.add(User(username='dwi', email='dwi@company.co.id', password='dwiPass99', role='user', note='Too many tickets, too little time.'))
                db.session.add(User(username='eko', email='eko@company.co.id', password='ekoSecure1', role='user', note='Engineering is in my blood.'))
                db.session.add(User(username='fajar', email='fajar@company.co.id', password='fajarKey2', role='user', note='Procurement is like treasure hunting every day.'))
                db.session.add(User(username='gina', email='gina@company.co.id', password='ginaLove3', role='user', note='Some customers make my day, others ruin it.'))
                db.session.add(User(username='hani', email='hani@company.co.id', password='haniPass4', role='user', note='Law and order keep me motivated.'))
                db.session.add(User(username='indra', email='indra@company.co.id', password='indraPass5', role='user', note='Research fuels my curiosity.'))
                db.session.add(User(username='joko', email='joko@company.co.id', password='jokoPass6', role='user', note='Warehouse life is harder than people think.'))
                db.session.add(User(username='kiki', email='kiki@company.co.id', password='kikiPass7', role='user', note='Managing projects is like solving puzzles.'))
                db.session.add(User(username='lina', email='lina@company.co.id', password='linaPass8', role='user', note='Office admin is the backbone nobody notices.'))
                db.session.add(User(username='mario', email='mario@company.co.id', password='marioPass9', role='user', note='Keeping security tight is my pride.'))
                db.session.add(User(username='nina', email='nina@company.co.id', password='ninaPass10', role='user', note='Endless audits are draining my soul.'))
                db.session.add(User(username='opal', email='opal@company.co.id', password='opalPass11', role='user', note='Training others is the best part of my day.'))
                db.session.add(User(username='putra', email='putra@company.co.id', password='putraPass12', role='user', note='Production deadlines never stop.'))
                db.session.add(User(username='qori', email='qori@company.co.id', password='qoriPass13', role='user', note='PR is all about making problems disappear.'))
                db.session.commit()
            break
        except:
            print("Database not ready, retrying in 3 seconds...")
            time.sleep(3)

if __name__ == '__main__':
    with app.app_context():
        import time
        time.sleep(2)
        create_tables()
    app.run(host='0.0.0.0', port=5000)