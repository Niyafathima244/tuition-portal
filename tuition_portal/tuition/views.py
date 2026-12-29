from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.hashers import make_password, check_password
import os
from django.http import FileResponse
from django.conf import settings
from django.http import HttpResponse

from .models import (
    Student,
    Teacher,
    TeacherStudent,
    Attendance,
    StudyMaterial,
    ExamMark,
    FeePayment,
    Schedule,
    TeacherSchedule,
    StudentTimetable,
    Admin
)

# ---------------- HOME PAGES ----------------

def home(request):
    return render(request, 'tuition/home.html')


def login_page(request):
    return render(request, 'tuition/login.html')


# ---------------- ADMIN LOGIN ----------------

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        admin = Admin.objects.filter(username=username).first()

        if admin and admin.password and check_password(password, admin.password):
            request.session['admin_id'] = admin.admin_id
            return redirect('admin_home')

        return render(request, 'tuition/admin_login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'tuition/admin_login.html')


# ---------------- TEACHER LOGIN ----------------

def teacher_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        teacher = Teacher.objects.filter(username=username).first()

        if teacher and teacher.password and check_password(password, teacher.password):
            request.session['teacher_id'] = teacher.teacher_id
            return redirect('teacher_home')

        return render(request, 'tuition/teacher_login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'tuition/teacher_login.html')


# ---------------- STUDENT LOGIN ----------------

def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        student = Student.objects.filter(username=username).first()

        if student and student.password and check_password(password, student.password):
            request.session['student_id'] = student.student_id
            return redirect('student_home')

        return render(request, 'tuition/student_login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'tuition/student_login.html')


# ---------------- DASHBOARDS ----------------

def admin_home(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = get_object_or_404(Admin, admin_id=admin_id)

    return render(request, 'tuition/admin_home.html', {
        'admin': admin
    })


def teacher_home(request):
    teacher_id = request.session.get('teacher_id')

    if not teacher_id:
        return redirect('teacher_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    return render(request, 'tuition/teacher_home.html', {
        'teacher': teacher
    })


def student_home(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    return render(request, 'tuition/student_home.html', {
        'student': student
    })


# ---------------- ADMIN: STUDENTS ----------------

def manage_students(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        password = request.POST.get('password')

        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            date_of_birth=request.POST.get('date_of_birth'),
            username=request.POST.get('username'),
            password=make_password(password)
        )

        return redirect('manage_students')

    students = Student.objects.all()

    return render(request, 'tuition/manage_students.html', {
        'students': students
    })


def edit_student(request, student_id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    student = get_object_or_404(Student, student_id=student_id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.address = request.POST.get('address')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.username = request.POST.get('username')

        password = request.POST.get('password')

        if password:
            student.password = make_password(password)

        student.save()
        return redirect('manage_students')

    return render(request, 'tuition/edit_student.html', {
        'student': student
    })


def delete_student(request, student_id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    student = get_object_or_404(Student, student_id=student_id)
    student.delete()

    return redirect('manage_students')


# ---------------- ADMIN: TEACHERS ----------------

def manage_teachers(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        password = request.POST.get('password')

        Teacher.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            subject=request.POST.get('subject'),
            qualification=request.POST.get('qualification'),
            username=request.POST.get('username'),
            password=make_password(password)
        )

        return redirect('manage_teachers')

    teachers = Teacher.objects.all()

    return render(request, 'tuition/manage_teachers.html', {
        'teachers': teachers
    })


def edit_teacher(request, teacher_id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    if request.method == 'POST':
        teacher.name = request.POST.get('name')
        teacher.email = request.POST.get('email')
        teacher.phone = request.POST.get('phone')
        teacher.subject = request.POST.get('subject')
        teacher.qualification = request.POST.get('qualification')
        teacher.username = request.POST.get('username')

        password = request.POST.get('password')

        if password:
            teacher.password = make_password(password)

        teacher.save()
        return redirect('manage_teachers')

    return render(request, 'tuition/edit_teacher.html', {
        'teacher': teacher
    })


def delete_teacher(request, teacher_id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)
    teacher.delete()

    return redirect('manage_teachers')


# ---------------- TEACHER: ASSIGN STUDENTS ----------------
def assign_students(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = get_object_or_404(Admin, admin_id=admin_id)

    if request.method == 'POST':
        student_id = request.POST.get('student')
        teacher_id = request.POST.get('teacher')
        class_name = request.POST.get('class_name', '').strip()
        subject = request.POST.get('subject', '').strip()

        if student_id and teacher_id and class_name and subject:
            student = get_object_or_404(
                Student, student_id=student_id
            )

            teacher = get_object_or_404(
                Teacher, teacher_id=teacher_id
            )

            TeacherStudent.objects.update_or_create(
                teacher=teacher,
                student=student,
                defaults={
                    'class_name': class_name,
                    'subject': subject
                }
            )

            return redirect('assign_students')

    students = Student.objects.all()
    teachers = Teacher.objects.all()

    assignments = TeacherStudent.objects.select_related(
        'student', 'teacher'
    )

    return render(request, 'tuition/assign_students.html', {
        'admin': admin,
        'students': students,
        'teachers': teachers,
        'assignments': assignments
    })

# ---------------- TEACHER: ASSIGNED STUDENTS ----------------

def assigned_students(request):
    teacher_id = request.session.get('teacher_id')

    if not teacher_id:
        return redirect('teacher_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    assignments = TeacherStudent.objects.filter(
        teacher=teacher
    ).select_related('student')

    return render(request, 'tuition/assigned_students.html', {
        'teacher': teacher,
        'assignments': assignments
    })
# ---------------- TEACHER: ATTENDANCE ----------------

def mark_attendance(request):
    teacher_id = request.session.get('teacher_id')

    if not teacher_id:
        return redirect('teacher_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    assignments = TeacherStudent.objects.filter(
        teacher=teacher
    ).select_related('student')

    students = [item.student for item in assignments]

    if request.method == 'POST':
        date = request.POST.get('date')

        if date:
            for student in students:
                status = request.POST.get(
                    f'attendance_{student.student_id}'
                )

                if status in ['Present', 'Absent']:
                    Attendance.objects.update_or_create(
                        student=student,
                        teacher=teacher,
                        date=date,
                        defaults={'status': status}
                    )

        return redirect('mark_attendance')

    return render(request, 'tuition/mark_attendance.html', {
        'students': students,
        'teacher': teacher
    })


# ---------------- TEACHER: STUDY MATERIALS ----------------

def study_materials(request):
    teacher_id = request.session.get('teacher_id')

    if not teacher_id:
        return redirect('teacher_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    if request.method == 'POST':
        title = request.POST.get('title')
        file = request.FILES.get('file')

        if title and file:
            StudyMaterial.objects.create(
                title=title,
                file=file
            )

        return redirect('study_materials')

    materials = StudyMaterial.objects.all().order_by('-uploaded_date')

    return render(request, 'tuition/study_materials.html', {
        'materials': materials,
        'teacher': teacher
    })


# ---------------- TEACHER: EXAM MARKS ----------------

def exam_marks(request):
    teacher_id = request.session.get('teacher_id')

    if not teacher_id:
        return redirect('teacher_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    assignments = TeacherStudent.objects.filter(
        teacher=teacher
    ).select_related('student')

    students = [item.student for item in assignments]

    if request.method == 'POST':
        student_id = request.POST.get('student')
        exam = request.POST.get('exam')
        subject = request.POST.get('subject')
        marks_value = request.POST.get('marks')

        student = get_object_or_404(
            Student,
            student_id=student_id,
            teacherstudent__teacher=teacher
        )

        try:
            marks_value = int(marks_value)
        except (TypeError, ValueError):
            marks_value = -1

        if exam and subject and 0 <= marks_value <= 100:
            ExamMark.objects.create(
                student=student,
                teacher=teacher,
                exam=exam,
                subject=subject,
                marks=marks_value
            )

        return redirect('exam_marks')

    marks = ExamMark.objects.filter(
        teacher=teacher
    ).select_related('student').order_by('student__name')

    return render(request, 'tuition/exam_marks.html', {
        'students': students,
        'marks': marks,
        'teacher': teacher
    })

# ---------------- TEACHER: VIEW SCHEDULE ----------------

def schedules(request):
    teacher_id = request.session.get('teacher_id')

    if not teacher_id:
        return redirect('teacher_login')

    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)

    teacher_schedules = TeacherSchedule.objects.filter(
        teacher=teacher
    ).order_by('day', 'start_time')

    return render(request, 'tuition/schedules.html', {
        'schedules': teacher_schedules,
        'teacher': teacher
    })

# ---------------- STUDENT: PROFILE ----------------

def student_profile(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    return render(request, 'tuition/student_profile.html', {
        'student': student
    })


# ---------------- STUDENT: ATTENDANCE ----------------

def student_attendance(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    attendance = Attendance.objects.filter(
        student=student
    ).order_by('-date')

    return render(request, 'tuition/student_attendance.html', {
        'attendance': attendance
    })


# ---------------- STUDENT: EXAM MARKS ----------------

def student_marks(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    marks = ExamMark.objects.filter(
        student=student
    ).order_by('exam')

    return render(request, 'tuition/student_marks.html', {
        'marks': marks
    })


# ---------------- STUDENT: STUDY MATERIALS ----------------

def student_materials(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    materials = StudyMaterial.objects.all().order_by('-uploaded_date')

    return render(request, 'tuition/student_materials.html', {
        'student': student,
        'materials': materials
    })


# ---------------- STUDENT: FEE STATUS ----------------

def fee_status(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    fees = FeePayment.objects.filter(
        student=student
    ).order_by('-id')

    return render(request, 'tuition/fee_status.html', {
        'fees': fees
    })

# ---------------- STUDENT: VIEW TIMETABLE ----------------

def student_timetable(request):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    student = get_object_or_404(Student, student_id=student_id)

    schedules = StudentTimetable.objects.filter(
        student=student
    ).order_by('day', 'start_time')

    return render(request, 'tuition/student_timetable.html', {
        'student': student,
        'schedules': schedules
    })


# ---------------- ADMIN: ATTENDANCE REPORT ----------------

def attendance_report(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    attendance = Attendance.objects.all().order_by('-date')

    return render(request, 'tuition/attendance_report.html', {
        'attendance': attendance
    })


# ---------------- ADMIN: FEE MANAGEMENT ----------------

def manage_fees(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        student_id = request.POST.get('student')
        student = get_object_or_404(Student, student_id=student_id)

        FeePayment.objects.create(
            student=student,
            month=request.POST.get('month'),
            amount=request.POST.get('amount'),
            payment_date=request.POST.get('payment_date') or None,
            status=request.POST.get('status')
        )

        return redirect('manage_fees')

    students = Student.objects.all()
    fees = FeePayment.objects.all().order_by('-id')

    return render(request, 'tuition/manage_fees.html', {
        'students': students,
        'fees': fees
    })


# ---------------- ADMIN: PAYMENT RECEIPT ----------------

def payment_receipt(request, fee_id):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    fee = get_object_or_404(FeePayment, id=fee_id)

    return render(request, 'tuition/payment_receipt.html', {
        'fee': fee
    })


# ---------------- ADMIN: EXAM RESULTS ----------------

def exam_results(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    marks = ExamMark.objects.all().order_by('student__name')

    return render(request, 'tuition/exam_results.html', {
        'marks': marks
    })


# ---------------- ADMIN: CREATE ADMIN ACCOUNT ----------------

def add_admin(request):
    admin_id = request.session.get('admin_id')

    if Admin.objects.exists() and not admin_id:
        return redirect('admin_login')

    if request.method == 'POST':
        name = request.POST.get('name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if name and username and password:
            Admin.objects.create(
                name=name,
                username=username,
                password=make_password(password)
            )

            return redirect('admin_login')

    return render(request, 'tuition/add_admin.html')


# ---------------- LOGOUT ----------------

def student_logout(request):
    request.session.flush()
    return redirect('student_login')


def teacher_logout(request):
    request.session.flush()
    return redirect('teacher_login')


def admin_logout(request):
    request.session.flush()
    return redirect('admin_login')

# ---------------- ADMIN: ADD TEACHER SCHEDULE ----------------

def add_teacher_schedule(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        teacher_id = request.POST.get('teacher')

        teacher = get_object_or_404(
            Teacher,
            teacher_id=teacher_id
        )

        TeacherSchedule.objects.create(
            teacher=teacher,
            day=request.POST.get('day'),
            class_name=request.POST.get('class_name'),
            subject=request.POST.get('subject'),
            start_time=request.POST.get('start_time'),
            end_time=request.POST.get('end_time'),
            room=request.POST.get('room')
        )

        return redirect('add_teacher_schedule')

    teachers = Teacher.objects.all()
    schedules = TeacherSchedule.objects.select_related(
        'teacher'
    ).order_by('day', 'start_time')

    return render(request, 'tuition/add_teacher_schedule.html', {
        'teachers': teachers,
        'schedules': schedules
    })

## ---------------- ADMIN: ADD STUDENT TIMETABLE ----------------

def add_student_timetable(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        student_id = request.POST.get('student')
        teacher_id = request.POST.get('teacher')

        student = get_object_or_404(
            Student,
            student_id=student_id
        )

        teacher = get_object_or_404(
            Teacher,
            teacher_id=teacher_id
        )

        StudentTimetable.objects.create(
            student=student,
            teacher=teacher,
            day=request.POST.get('day'),
            class_name=request.POST.get('class_name'),
            subject=request.POST.get('subject'),
            start_time=request.POST.get('start_time'),
            end_time=request.POST.get('end_time'),
            room=request.POST.get('room')
        )

        return redirect('add_student_timetable')

    students = Student.objects.all()
    teachers = Teacher.objects.all()

    timetables = StudentTimetable.objects.select_related(
        'student',
        'teacher'
    ).order_by('day', 'start_time')

    return render(request, 'tuition/add_student_timetable.html', {
        'students': students,
        'teachers': teachers,
        'timetables': timetables
    })

    from django.contrib.auth.hashers import make_password

def add_admin(request):
    if not request.session.get('admin_id'):
        return redirect('admin_login')

    if request.method == 'POST':
        name = request.POST.get('name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        Admin.objects.create(
            name=name,
            username=username,
            password=make_password(password)
        )

        return redirect('admin_home')

    return render(request, 'tuition/add_admin.html')

def download_material(request, material_id):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('student_login')

    material = get_object_or_404(StudyMaterial, id=material_id)

    file_path = material.file.path

    if os.path.exists(file_path):
        return FileResponse(
            open(file_path, 'rb'),
            as_attachment=True,
            filename=os.path.basename(file_path)
        )

    return HttpResponse("File not found.")