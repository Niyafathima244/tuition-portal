from django.db import models

class Admin(models.Model):
    admin_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    date_of_birth = models.DateField()

    username = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True
    )

    password = models.CharField(
        max_length=128,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name

class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)

    username = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True
    )

    password = models.CharField(
        max_length=128,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name

class TuitionClass(models.Model):
    class_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE)

    def __str__(self):
        return self.class_name


class StudentClass(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    tuition_class = models.ForeignKey(TuitionClass,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student.name} - {self.tuition_class.class_name}"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, null=True, blank=True)
    tuition_class = models.ForeignKey(
        TuitionClass,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    date = models.DateField()
    status = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.student.name} - {self.date}"


class StudyMaterial(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='study_materials/')
    uploaded_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class ExamMark(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    exam = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()

    def __str__(self):
        return f"{self.student.name} - {self.exam}"


class FeePayment(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    payment_date = models.DateField(null=True,blank=True)
    status = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.student.name} - {self.month}"


class Schedule(models.Model):
    day = models.CharField(max_length=20)
    class_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    teacher = models.CharField(max_length=100)
    time = models.CharField(max_length=50)
    room = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.day} - {self.class_name}"

class TeacherStudent(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    class_name = models.CharField(max_length=100, blank=True, default="")
    subject = models.CharField(max_length=100, blank=True, default="")

    class Meta:
        unique_together = ('teacher', 'student')

    def __str__(self):
        return f"{self.teacher.name} - {self.student.name}"

class ExamMark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, null=True, blank=True)
    exam = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()
    maximum_mark = models.IntegerField(default=100)

    def __str__(self):
        return f"{self.student.name} - {self.exam}"

class TeacherSchedule(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    day = models.CharField(max_length=20)
    class_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.teacher.name} - {self.day} - {self.subject}"


class StudentTimetable(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE,null=True,blank=True)
    day = models.CharField(max_length=20)
    class_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=50)

    def __str__(self):

        return f"{self.student.name} - {self.day} - {self.subject}"

