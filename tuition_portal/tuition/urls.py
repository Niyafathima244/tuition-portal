from django.urls import path
from . import views


urlpatterns = [

    # Home and Login
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('teacher-login/', views.teacher_login, name='teacher_login'),
    path('student-login/', views.student_login, name='student_login'),

    # Home Pages
    path('admin-home/', views.admin_home, name='admin_home'),
    path('teacher-home/', views.teacher_home, name='teacher_home'),
    path('student-home/', views.student_home, name='student_home'),

    # Teacher Module
    path(
        'assigned-students/',
        views.assigned_students,
        name='assigned_students'
    ),

    path(
        'mark-attendance/',
        views.mark_attendance,
        name='mark_attendance'
    ),

    path(
        'study-materials/',
        views.study_materials,
        name='study_materials'
    ),

    path(
        'exam-marks/',
        views.exam_marks,
        name='exam_marks'
    ),

    path(
        'schedules/',
        views.schedules,
        name='schedules'
    ),

    # Student Module
    path(
        'student-profile/',
        views.student_profile,
        name='student_profile'
    ),

    path(
        'student-attendance/',
        views.student_attendance,
        name='student_attendance'
    ),

    path(
        'student-marks/',
        views.student_marks,
        name='student_marks'
    ),

    path(
        'student-materials/',
        views.student_materials,
        name='student_materials'
    ),
    path(
    'download-material/<int:material_id>/',
    views.download_material,
    name='download_material'
    ),

    path(
        'fee-status/',
        views.fee_status,
        name='fee_status'
    ),

    path(
        'student-timetable/',
        views.student_timetable,
        name='student_timetable'
    ),

    # Admin - Students
    path(
        'manage-students/',
        views.manage_students,
        name='manage_students'
    ),

    path(
        'edit-student/<int:student_id>/',
        views.edit_student,
        name='edit_student'
    ),

    path(
        'delete-student/<int:student_id>/',
        views.delete_student,
        name='delete_student'
    ),

    # Admin - Teachers
    path(
        'manage-teachers/',
        views.manage_teachers,
        name='manage_teachers'
    ),

    path(
        'edit-teacher/<int:teacher_id>/',
        views.edit_teacher,
        name='edit_teacher'
    ),

    path(
        'delete-teacher/<int:teacher_id>/',
        views.delete_teacher,
        name='delete_teacher'
    ),

    # Admin - Classes
    path(
        'assign-students/',
        views.assign_students,
        name='assign_students'
    ),

    # Admin - Attendance
    path(
        'attendance-report/',
        views.attendance_report,
        name='attendance_report'
    ),

    # Admin - Fees
    path(
        'manage-fees/',
        views.manage_fees,
        name='manage_fees'
    ),

    path(
        'payment-receipt/<int:fee_id>/',
        views.payment_receipt,
        name='payment_receipt'
    ),

    # Admin - Examination
    path(
        'exam-results/',
        views.exam_results,
        name='exam_results'
    ),
    path('add-admin/',views.add_admin,name='add_admin'),
    path('student-logout/',views.student_logout,name='student_logout'),
    path('teacher-logout/',views.teacher_logout,name='teacher_logout'),
    path('admin-logout/',views.admin_logout,name='admin_logout'),
    path(
        'add-teacher-schedule/',
        views.add_teacher_schedule,
        name='add_teacher_schedule'
    ),

    path(
        'add-student-timetable/',
        views.add_student_timetable,
        name='add_student_timetable'
    ),

    path('add-admin/', views.add_admin, name='add_admin'),
]