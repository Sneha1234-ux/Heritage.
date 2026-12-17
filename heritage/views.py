from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
from django.contrib.auth import authenticate,logout,login
from .models import *
from datetime import date

def index(request):
    data = Monument.objects.all()
    return render(request, 'index.html', {'data': data})

def architecture(request):
    return render(request, 'architecture.html')

def login(request):
    error = ""

    if request.method == 'POST':
        u = request.POST.get('uname')
        p = request.POST.get('pswd')

        user = auth.authenticate(username=u, password=p)

        if user is not None:
            auth.login(request, user)

            if user.is_staff:
                error = "no"
            else:
                error = "not"
        else:
            error = "invalid"

    d = {'error': error}
    return render(request, 'login.html', d)

def signup(request):
    error = ""
    if request.method == 'POST':
        f = request.POST['fname']
        l = request.POST['lname']
        e = request.POST['email']
        con = request.POST['contact']
        gen = request.POST['gender']
        d = request.POST['dob']
        p = request.POST['password']
        i = request.FILES.get('profile_pic')

        try:
            user = User.objects.create_user(
                first_name=f,
                last_name=l,
                username=e,
                password=p
            )

            Signup.objects.create(
                user=user,
                mobile=con,
                image=i,
                gender=gen,
                dob=d
            )

            error = "no"

        except:
            error = "yes"

    d = {'error': error}
    return render(request, 'signup.html', d)

def contact_us(request):
    error=""
    if request.method=="POST":
        n=request.POST['fname']
        e=request.POST['email']
        m=request.POST['mobile']
        p=request.POST['purpose']
        try:
            Contact.objects.create(c_name=n,c_email=e,c_mobile=m,c_purpose=p)
            error="no"
        except:
            error="yes"
    d={'error':error}
    return render(request,'contact_us.html',d)


def admin_home(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    total_monuments = Monument.objects.count()
    total_users = User.objects.filter(is_staff=False).count()
    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status="Pending").count()

    d = {
        'total_monuments': total_monuments,
        'total_users': total_users,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
    }

    return render(request, 'admin_home.html', d)

def logout(request):
    auth.logout(request)
    return redirect('/')

def user_home(request):
    if not request.user.is_authenticated:
        return redirect('login')

    data = Monument.objects.all()

    return render(request, 'user_home.html', {'data': data})

def add_monument(request):
    error = ""

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    if request.method == 'POST':
        pn = request.POST.get('pname', '').strip()
        ps = request.POST.get('pstate', '').strip()
        pc = request.POST.get('pcity', '').strip()
        tp = request.POST.get('tprice', '').strip()
        st = request.POST.get('status', '').strip()
        act = request.POST.get('activity', '').strip()
        ph = request.POST.get('phistory', '').strip()
        i = request.FILES.get('image')

        if not pn:
            error = "name_empty"
        elif not ps:
            error = "state_empty"
        elif not pc:
            error = "city_empty"
        elif not tp:
            error = "price_empty"
        elif not tp.isdigit():
            error = "price_invalid"
        elif not i:
            error = "image_empty"
        elif not act:
            error = "activity_empty"
        elif not ph:
            error = "history_empty"
        else:
            try:
                Monument.objects.create(
                    p_name=pn,
                    p_state=ps,
                    p_city=pc,
                    t_price=tp,
                    status=st,
                    activity=act,
                    image=i,
                    history=ph
                )
                error = "no"
            except:
                error = "yes"

    d = {'error': error}
    return render(request, 'add_monument.html', d)


def view_monuments_admin(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Monument.objects.all()
    d = {'data': data}

    return render(request, 'view_monuments_admin.html', d)

def delete_monument(request, id):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Monument.objects.get(id=id)
    data.delete()

    return redirect('view_monuments_admin')

def edit_monument(request,pid):
    error=""

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Monument.objects.get(id=pid)
    if request.method=='POST':
        pn = request.POST['pname']
        ps = request.POST['pstate']
        pc = request.POST['pcity']
        tp = request.POST['tprice']
        st = request.POST['status']
        act = request.POST['activity']
        ph = request.POST['phistory']
        data.p_name=pn
        data.p_state=ps
        data.p_city=pc
        data.t_price=tp
        data.status=st
        data.activity=act
        data.history=ph
        try:
            data.save()
            error="no"
        except:
            error="yes"
        try:
            i = request.FILES['image']
            data.image=i
            data.save()
            error="no"
        except:
            pass
    d={'data':data,'error':error}
    return render(request,'edit_monument.html',d)

def view_booking_admin(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Booking.objects.all()
    d = {'data': data}

    return render(request, 'view_booking_admin.html', d)

def view_monuments_user(request):
    data=Monument.objects.all()
    d={'data':data}
    return render(request,'view_monuments_user.html',d)

def change_password_user(request):

    error = ""

    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':

        c = request.POST.get('currentpassword')
        n = request.POST.get('newpassword')
        cp = request.POST.get('confirmpassword')

        if not c or not n or not cp:
            error = "yes"

        elif n != cp:
            error = "match"

        else:
            u = request.user

            if u.check_password(c):
                u.set_password(n)
                u.save()

                error = "no"

                # Password change ke baad user ko dobara login karna padega
                auth.logout(request)

            else:
                error = "not"

    d = {'error': error}

    return render(request, 'change_password_user.html', d)

def change_password_admin(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    error = ""

    if request.method == 'POST':

        c = request.POST.get('currentpassword', '').strip()
        n = request.POST.get('newpassword', '').strip()
        cp = request.POST.get('confirmpassword', '').strip()

        if not c:
            error = "current_empty"

        elif not n:
            error = "new_empty"

        elif not cp:
            error = "confirm_empty"

        elif n != cp:
            error = "match"

        elif not request.user.check_password(c):
            error = "not"

        else:
            request.user.set_password(n)
            request.user.save()

            error = "no"

            auth.logout(request)

    d = {'error': error}

    return render(request, 'change_password_admin.html', d)

def edit_profile(request):
    error=""

    if not request.user.is_authenticated:
        return redirect('login')
    
    data=User.objects.get(id=request.user.id)
    data2=Signup.objects.get(user=data)
    if request.method=='POST':
        f = request.POST['fname']
        l = request.POST['lname']
        c = request.POST['contact']
        g = request.POST['gender']
        do = request.POST['dob']
        data.first_name=f
        data.last_name=l
        data2.mobile=c
        data2.gender=g
        data2.dob=do
        try:
            data.save()
            data2.save()
            error="no"
        except:
            error="yes"
        try:
            i=request.FILES['image']
            data2.image=i
            data2.save()
            error="no"
        except:
            pass
    d={'data':data,'data2':data2,'error':error}
    return render(request,'edit_profile.html',d)


def user_booking(request):
    if not request.user.is_authenticated:
        return redirect('login')

    data = Booking.objects.filter(email=request.user.username)

    d = {'data': data}

    return render(request, 'user_booking.html', d)

def book_monument(request, id):
    error = ""

    if not request.user.is_authenticated:
        return redirect('login')

    data = Monument.objects.get(id=id)
    data2 = Signup.objects.get(user=request.user)

    if request.method == 'POST':

        b = request.POST.get('booking_date')

        # Validate visit date on the server
        try:
            visit_date = date.fromisoformat(b)

            if visit_date < date.today():
                error = "past"

        except (ValueError, TypeError):
            error = "invalid"

        if error == "":
            f = request.POST['fname']
            l = request.POST['lname']
            name = f + " " + l

            e = request.POST['email']
            c = request.POST['contact']
            c2 = request.POST.get('contact2', '')
            tt = request.POST['total_ticket']
            p = request.POST['price']
            add = request.POST['address']

            total_price = int(p) * int(tt)

            Booking.objects.create(
                full_name=name,
                email=e,
                contact=c,
                contact2=c2,
                booking_date=b,
                total_ticket=tt,
                price=total_price,
                address=add,
                monument=data,
                status="Pending"
            )

            error = "no"

    dd = {
        'data': data,
        'data2': data2,
        'error': error,
        'today': date.today().isoformat()
    }

    return render(request, 'book_monument.html', dd)

def change_status(request, id):

    error=""

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Booking.objects.get(id=id)

    if request.method == 'POST':
        s = request.POST['rstatus']
        data.status = s

        try:
            data.save()
            error = "no"
        except:
            error = "yes"

    d = {'data': data, 'error': error}

    return render(request, 'change_status.html', d)


def view_user(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Signup.objects.all()
    d = {'data': data}

    return render(request, 'view_user.html', d)

def delete_user(request, id):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = User.objects.get(id=id)
    data.delete()

    return redirect('view_user')

def delete_booking(request, id):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Booking.objects.get(id=id)
    data.delete()

    return redirect('view_booking_admin')

def cancel_booking(request, id):

    if not request.user.is_authenticated:
        return redirect('login')

    data = Booking.objects.get(
        id=id,
        email=request.user.username
    )

    data.delete()

    return redirect('user_booking')

def view_contact(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Contact.objects.all()
    d = {'data': data}

    return render(request, 'view_contact.html', d)

def delete_contact(request,id):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    data = Contact.objects.get(id=id)
    data.delete()
    return redirect('view_contact')


def search(request):
    n=request.POST['name']
    data = Monument.objects.filter(
        p_name__icontains=n
    ) | Monument.objects.filter(
        p_city__icontains=n
    ) | Monument.objects.filter(
        p_state__icontains=n
    )
    d={'data':data}
    return render(request,'view_monuments_user.html',d)

def searchh(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    n = request.POST['name']

    data = Booking.objects.filter(
        email__icontains=n
    )

    d = {'data': data}

    return render(request, 'view_booking_admin.html', d)

def more_detail(request,id):
    data = Monument.objects.get(id=id)
    d = {'data':data}
    return render(request,'more_detail.html',d)

