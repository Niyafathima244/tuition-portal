from django.contrib import admin
from .models import (Student,Teacher,TuitionClass,StudentClass,Attendance,StudyMaterial,ExamMark,FeePayment,Schedule)


admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(TuitionClass)
admin.site.register(StudentClass)
admin.site.register(Attendance)
admin.site.register(StudyMaterial)
admin.site.register(ExamMark)
admin.site.register(FeePayment)
admin.site.register(Schedule)