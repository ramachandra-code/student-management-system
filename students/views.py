from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .forms import StudentForm
from .models import Student


# ==========================================
# 1. ADD STUDENT
# ==========================================

@login_required
def add_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Student added successfully!"
            )

            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'students/add_student.html',
        {'form': form}
    )


# ==========================================
# 2. DISPLAY STUDENTS
# ==========================================

@login_required
def student_list(request):

    query = request.GET.get('q', '').strip()
    department = request.GET.get('department', '').strip()
    year = request.GET.get('year', '').strip()

    students = Student.objects.all().order_by('id')

    # Search by name or roll number
    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(roll_number__icontains=query)
        )

    # Filter by department
    if department:
        students = students.filter(
            department__iexact=department
        )

    # Filter by academic year
    if year:
        students = students.filter(year=year)

    # Get available departments
    departments = (
        Student.objects
        .values_list('department', flat=True)
        .distinct()
        .order_by('department')
    )

    # Pagination: 5 students per page
    paginator = Paginator(students, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'students': page_obj,
        'page_obj': page_obj,
        'query': query,
        'selected_department': department,
        'selected_year': year,
        'departments': departments,
    }

    return render(
        request,
        'students/student_list.html',
        context
    )


# ==========================================
# 3. EDIT STUDENT
# ==========================================

@login_required
def edit_student(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Student updated successfully!"
            )

            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/edit_student.html',
        {'form': form}
    )


# ==========================================
# 4. DELETE STUDENT
# ==========================================

@login_required
def delete_student(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if request.method == 'POST':

        student.delete()

        messages.success(
            request,
            "Student deleted successfully!"
        )

        return redirect('student_list')

    return render(
        request,
        'students/delete_student.html',
        {'student': student}
    )


# ==========================================
# 5. DASHBOARD
# ==========================================

@login_required
def dashboard(request):

    # Total students
    total_students = Student.objects.count()

    # Total departments
    total_departments = (
        Student.objects
        .values('department')
        .distinct()
        .count()
    )

    # Department-wise student statistics
    department_stats = (
        Student.objects
        .values('department')
        .annotate(total=Count('id'))
        .order_by('department')
    )

    context = {
        'total_students': total_students,
        'total_departments': total_departments,
        'department_stats': department_stats,
    }

    return render(
        request,
        'students/dashboard.html',
        context
    )


# ==========================================
# 6. USER LOGIN
# ==========================================

def user_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                "Login successful!"
            )

            return redirect('dashboard')

        else:
            messages.error(
                request,
                "Invalid username or password"
            )

    return render(
        request,
        'students/login.html'
    )


# ==========================================
# 7. USER LOGOUT
# ==========================================

@login_required
@require_POST
def logout_view(request):

    logout(request)

    return redirect('login')