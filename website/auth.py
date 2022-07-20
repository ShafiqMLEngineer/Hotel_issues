from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User,Admin
# from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from flask_login import login_user, login_required, logout_user, current_user


auth = Blueprint('auth', __name__)


@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()#----------------yaha sy database me sy hotel ko le kr dropdown me dalna
        if user:
            if user.password==password:
                flash('Logged in successfully!', category='success')
                login_user(user, remember=True)
                return redirect(url_for('views.home'))
            else:
                flash('Incorrect password, try again.', category='error')
        else:
            flash('Email does not exist.', category='error')

    return render_template("login.html", user=current_user)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        email = request.form.get('email')
        hotel = request.form.get('hotel')
        first_name = request.form.get('firstName')
        password1 = request.form.get('password1')
        password2 = request.form.get('password2')
        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email or Hotel is already exists.', category='error')

        elif len(email) < 4:
            flash('Email must be greater than 3 characters.', category='error')
        elif len(first_name) < 2:
            flash('First name must be greater than 1 character.', category='error')
        elif password1 != password2:
            flash('Passwords don\'t match.', category='error')
        elif len(password1) < 7:
            flash('Password must be at least 7 characters.', category='error')
        else:
            new_user = User(email=email, hotel=hotel, first_name=first_name, password=password1)
            # generate_password_hash( password1, method='sha256') #for making hash password
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user, remember=True)
            flash('Account created!', category='success')

            return redirect(url_for('views.home'))

    return render_template("sign_up.html", user=current_user)

# --------------------------------------------
@auth.route('/owner',methods = ['GET','POST'])
def owner():
    Ad = Admin.query.all()
    if len(Ad)<1:
        admin = Admin(email='shamzee@gmail.com', password='shamzee321@#')
        db.session.add(admin)
        db.session.commit()
    # ----------------------------------
    # ----------------------------------
    if request.method == 'POST':
        email = request.form.get('uemail')
        password1 = request.form.get('upass')
        user = Admin.query.all()#----------------yaha sy database me sy hotel ko le kr dropdown me dalna
        print(user)
        for u in user:
            if u.password==password1:
                # check_password_hash
                flash('Logged in successfully!', category='success')
                # login_user(user, remember=True)
                all_users = User.query.all()
                return render_template('admin.html',userlist=all_users,user=current_user)
            else:
                flash('Incorrect password, try again.', category='error')
        else:
            flash('Email does not exist.', category='error')
    return render_template("owner.html", user=current_user)
    # return redirect(url_for('/'))
# ----------------------------------
@auth.route('/delete_user/<int:id>')
def delete_user(id):
    delet = User.query.get_or_404(id)
    try:
        db.session.delete(delet)
        db.session.commit()
        return redirect('/owner')
    except:
        return "there was a problem in deleting item..."
