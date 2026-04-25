import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miu_ams.settings')
django.setup()

from django.contrib.auth import get_user_model
from core.models import CustomUser, StudentProfile, LecturerProfile, Course, Enrollment

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@miu.edu', 'admin123', role='admin', first_name='System', last_name='Administrator')
    print("Superuser created: admin / admin123")

if not User.objects.filter(username='lecturer').exists():
    lecturer_user = User.objects.create_user('lecturer', 'lecturer@miu.edu', 'lecturer123', role='lecturer', first_name='John', last_name='Doe')
    LecturerProfile.objects.create(
        user=lecturer_user,
        full_name='Dr. John Doe',
        department='Computer Science',
        contact_email='lecturer@miu.edu'
    )
    print("Lecturer created: lecturer / lecturer123")

if not User.objects.filter(username='student').exists():
    student_user = User.objects.create_user('student', 'student@miu.edu', 'student123', role='student', first_name='Jane', last_name='Smith')
    StudentProfile.objects.create(
        user=student_user,
        full_name='Jane Smith',
        date_of_birth='2000-01-01',
        gender='F',
        program='BSc Computer Science',
        year_of_study=1,
        contact_email='student@miu.edu'
    )
    print("Student created: student / student123")

print("Setup complete")
