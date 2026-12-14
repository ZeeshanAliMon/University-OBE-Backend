import re

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


# ─── Auth ─────────────────────────────────────────────────────────────────────

class User(AbstractUser):
    email               = models.EmailField(unique=True)   # login identifier
    must_change_password = models.BooleanField(default=False)  # True on first login
    ROLE_CHOICES = [
        ('qa',         'QA'),
        ('instructor', 'Instructor'),
        ('student',    'Student'),
        ('admission',  'Admission'),
        ('dept_admin', 'Department Admin'),
        ('admin',      'Admin'),
    ]
    role = models.CharField(
        max_length=20, choices=ROLE_CHOICES,
        blank=True, default='',   # blank — admin must consciously pick a role
    )

    groups = models.ManyToManyField(
        'auth.Group', blank=True,
        related_name='core_users', related_query_name='core_user',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission', blank=True,
        related_name='core_users', related_query_name='core_user',
    )

    class Meta:
        verbose_name        = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        full = self.get_full_name()
        return f"{full} ({self.username})" if full else self.username


# ─── University Structure ─────────────────────────────────────────────────────

class Department(models.Model):
    dept_id    = models.CharField(max_length=50, unique=True)   # e.g. 'computing', 'business'
    name       = models.CharField(max_length=200, unique=True)
    vision     = models.TextField(blank=True)
    mission    = models.TextField(blank=True)
    # Cohort Level GA: combined = this % of direct + the rest of indirect.
    direct_weight = models.PositiveSmallIntegerField(default=80)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Department'
        verbose_name_plural = 'Departments'
        ordering            = ['name']

    def __str__(self):
        return self.name


class Program(models.Model):
    name       = models.CharField(max_length=200)
    code       = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(
        Department, on_delete=models.PROTECT,   # FIXED: was CASCADE
        related_name='programs'
    )
    vision     = models.TextField(blank=True)
    mission    = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Program'
        verbose_name_plural = 'Programs'
        ordering            = ['code']

    def __str__(self):
        return f"{self.code} — {self.name}"


class ProgramObjective(models.Model):
    program     = models.ForeignKey(
        Program, on_delete=models.CASCADE, related_name='objectives'
    )
    code        = models.CharField(max_length=10)   # 'PO1', 'PO2'
    description = models.TextField(blank=True)

    class Meta:
        verbose_name        = 'Program Objective'
        verbose_name_plural = 'Program Objectives'
        unique_together     = ('program', 'code')
        ordering            = ['code']

    def __str__(self):
        return f"{self.program.code} | {self.code}"


class GraduateAttribute(models.Model):
    ga_id       = models.CharField(max_length=30, unique=True)
    name        = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    department  = models.ForeignKey(
        Department, on_delete=models.PROTECT,   # FIXED: NOT NULL — GA must have a dept
        related_name='graduate_attributes'
    )
    program     = models.ForeignKey(
        Program, on_delete=models.SET_NULL,     # optional program scope
        related_name='graduate_attributes',
        null=True, blank=True
    )
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Graduate Attribute'
        verbose_name_plural = 'Graduate Attributes'
        ordering            = ['ga_id']

    def __str__(self):
        return f"{self.ga_id} — {self.name}"


class POGAMapping(models.Model):
    program_objective  = models.ForeignKey(
        ProgramObjective, on_delete=models.CASCADE, related_name='ga_mappings'
    )
    graduate_attribute = models.ForeignKey(
        GraduateAttribute, on_delete=models.CASCADE, related_name='po_mappings'
    )

    class Meta:
        verbose_name        = 'PO → GA Mapping'
        verbose_name_plural = 'PO → GA Mappings'
        unique_together     = ('program_objective', 'graduate_attribute')

    def __str__(self):
        return f"{self.program_objective} → {self.graduate_attribute.ga_id}"


# ─── People ───────────────────────────────────────────────────────────────────

class QAProfile(models.Model):
    user        = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='qa_profile'
    )
    department  = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='qa_staff'
    )
    employee_id = models.CharField(max_length=50, unique=True, blank=True)

    class Meta:
        verbose_name        = 'QA Profile'
        verbose_name_plural = 'QA Profiles'

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} — QA @ {self.department.name}"


class InstructorProfile(models.Model):
    user        = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='instructor_profile'
    )
    employee_id = models.CharField(max_length=50, unique=True, blank=True)   # FIXED: blank=True for consistency
    department  = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='instructors'
    )
    designation = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name        = 'Instructor Profile'
        verbose_name_plural = 'Instructor Profiles'

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} — {self.designation or 'Instructor'}"


class Student(models.Model):
    """
    Links an auth User to a student reg_no.
    Same pattern as InstructorProfile and QAProfile.

    Created either:
    a) When admission officer creates a student and assigns them a login, or
    b) Manually in admin.

    reg_no must match AdmissionStudent.reg_no for full data access.
    """
    BATCH_YEAR_CHOICES = [(y, str(y)) for y in range(2018, 2035)]

    user        = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='student_profile'
    )
    reg_no      = models.CharField(max_length=60, unique=True)
    program     = models.ForeignKey(
        Program, on_delete=models.PROTECT, related_name='students'
    )
    department  = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='students',
        null=True, blank=True
    )
    batch_year  = models.IntegerField(null=True, blank=True)

    class Meta:
        verbose_name        = 'Student Profile'
        verbose_name_plural = 'Student Profiles'
        ordering            = ['reg_no']

    def __str__(self):
        return f"{self.reg_no} — {self.user.get_full_name() or self.user.username}"


# ─── QA Course Catalogue ─────────────────────────────────────────────────────

class Course(models.Model):
    COURSE_TYPE_CHOICES = [('core', 'Core'), ('elective', 'Elective')]
    COURSE_SUBTYPE_CHOICES = [('theory', 'Theory'), ('lab', 'Lab')]

    # unique=True removed — same course code can exist across multiple programs
    # within a department (e.g. CMC371 taught in both BSCS and BSSE).
    # Uniqueness is now enforced at the (code, department) level via
    # unique_together below — you can't add the same code twice in the same
    # department, but the same code can appear in different programs of that
    # same department as separate catalog entries.
    code         = models.CharField(max_length=30)
    title        = models.CharField(max_length=200)
    type         = models.CharField(max_length=10, choices=COURSE_TYPE_CHOICES, default='core')
    subtype         = models.CharField(max_length=10, choices=COURSE_SUBTYPE_CHOICES, default='theory')
    department   = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='courses'
    )
    program      = models.ForeignKey(
        Program, on_delete=models.PROTECT,
        related_name='courses', null=True, blank=True
    )
    mapped_gas   = models.ManyToManyField(
        GraduateAttribute, blank=True, related_name='courses'
    )
    credit_hours = models.IntegerField(default=3)
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Course'
        verbose_name_plural = 'Courses'
        ordering            = ['code']
        unique_together     = [('code', 'department', 'program')]

    def __str__(self):
        return f"{self.code} — {self.title}"


# ─── Course Learning Outcomes (CLOs) ────────────────────────────────────────
#
# Replaces the string-based ["CLO-1", "CLO-2"] JSON approach.
# UnitItem.mapped_clos and OBEQuestion.mapped_clos JSON fields are kept
# as migration path — they store CLO codes like "CLO-1" which match
# CLO.code below.
#

class CLO(models.Model):
    """
    A Course Learning Outcome — belongs to one InstructorCourse.
    mapped_ga: which Graduate Attribute this CLO contributes to.
    code: human-readable label like "CLO-1", "CLO-2" — matches JSON fields.
    """
    course      = models.ForeignKey(
        'InstructorCourse', on_delete=models.CASCADE, related_name='clos'
    )
    code        = models.CharField(max_length=20)          # e.g. "CLO-1"
    description = models.TextField(blank=True, default='') # e.g. "Explain syntax..."
    mapped_ga   = models.ForeignKey(
        GraduateAttribute, on_delete=models.SET_NULL,
        related_name='mapped_clos', null=True, blank=True
    )
    order       = models.PositiveSmallIntegerField(default=1)

    class Meta:
        verbose_name        = 'CLO'
        verbose_name_plural = 'CLOs'
        unique_together     = ('course', 'code')
        ordering            = ['order', 'code']

    def __str__(self):
        return f"{self.course.code} — {self.code}: {self.description[:60]}"


# ─── Instructor Course ────────────────────────────────────────────────────────

class InstructorCourse(models.Model):
    """
    Header record for an instructor's course offering.
    Grading system choices match frontend exactly:
      'ready1' → Standard absolute  (A=90+, B=80+, ...)
      'ready2' → Alternative absolute
      'custom' → Instructor-defined boundaries (stored in GradeScale)
    """
    GRADING_SYSTEM_CHOICES = [
        ('ready1', 'Standard Absolute'),
        ('ready2', 'Alternative Absolute'),
        ('custom', 'Custom'),
    ]

    instructor              = models.ForeignKey(
        InstructorProfile, on_delete=models.CASCADE, related_name='instructor_courses'
    )
    # Link to the catalog Course this offering is teaching. MarksCategory now
    # hangs off Course (see migration 0011) so that categories/units are shared
    # across every instructor/term teaching the same course, instead of being
    # duplicated per-offering. This FK is how InstructorCourse reaches them —
    # nullable/SET_NULL so existing rows created before this field don't break,
    # but every new InstructorCourse should have it set at creation time.
    catalog_course           = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='instructor_offerings'
    )
    frontend_id             = models.CharField(max_length=100, db_index=True)
    course_type             = models.CharField(
        max_length=10,
        choices=[('Theory', 'Theory'), ('Lab', 'Lab')],
        default='Theory'
    )
    code                    = models.CharField(max_length=30)
    title                   = models.CharField(max_length=200)
    department              = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='instructor_courses'
    )
    program                 = models.ForeignKey(
        Program, on_delete=models.PROTECT,
        related_name='instructor_courses', null=True, blank=True
    )
    credit_hours            = models.IntegerField(default=3)
    clo_count               = models.IntegerField(default=4)
    selected_grading_system = models.CharField(
        max_length=10, choices=GRADING_SYSTEM_CHOICES, default='ready1'
    )
    # Semester and academic year
    semester                = models.CharField(
        max_length=10, blank=True,
        choices=[
            ('1st','1st'),('2nd','2nd'),('3rd','3rd'),('4th','4th'),
            ('5th','5th'),('6th','6th'),('7th','7th'),('8th','8th'),
        ]
    )
    academic_year           = models.CharField(
        max_length=20, blank=True
    )   # e.g. 'Fall-2024', 'Spring-2025'

    # ── Semester lifecycle ────────────────────────────────────────────────────
    STATUS_CHOICES = [
        ('active', 'Active — editable'),
        ('closed', 'Closed — finalized, read-only'),
    ]
    status      = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    closed_at   = models.DateTimeField(null=True, blank=True)
    closed_by   = models.ForeignKey(
        'User', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='closed_courses'
    )
    # Teacher handed in final marks: read-only for the teacher and off their
    # dashboard, waiting for the admin to finalize or send it back.
    submitted_at        = models.DateTimeField(null=True, blank=True)
    # Warnings the teacher saw and accepted when submitting, shown to the admin.
    submission_warnings = models.JSONField(default=list, blank=True)
    returned_at         = models.DateTimeField(null=True, blank=True)
    return_note         = models.TextField(blank=True, default='')
    # A course from an earlier term, entered by the department. While it is still
    # active only the department sees it; once finalized it is a normal past course.
    is_historical       = models.BooleanField(default=False)

    created_at              = models.DateTimeField(auto_now_add=True)
    updated_at              = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Instructor Course'
        verbose_name_plural = 'Instructor Courses'
        # frontend_id now bakes in academic_year — same teacher+course in a
        # different term is a DIFFERENT row, never overwrites prior terms
        unique_together     = ('instructor', 'frontend_id')
        ordering            = ['-updated_at']

    @property
    def is_locked(self):
        return self.status == 'closed'

    def __str__(self):
        term = f" [{self.academic_year}]" if self.academic_year else ''
        return f"{self.code} — {self.title}{term} [{self.instructor.user.get_full_name() or self.instructor.user.username}] ({self.status})"


# ─── Grade Scale ─────────────────────────────────────────────────────────────

class GradeScale(models.Model):
    """
    Custom grade boundaries per course (used when selectedGradingSystem = 'custom').
    Frontend shape: { grade: string, percentage: string, points: string }
    """
    course         = models.ForeignKey(
        InstructorCourse, on_delete=models.CASCADE, related_name='grade_scale'
    )
    grade          = models.CharField(max_length=5)
    min_percentage = models.FloatField()
    points         = models.FloatField()
    order          = models.IntegerField(default=0)

    class Meta:
        verbose_name        = 'Grade Scale Entry'
        verbose_name_plural = 'Grade Scale'
        unique_together     = ('course', 'grade')
        ordering            = ['order']

    def __str__(self):
        return f"{self.course.code} | {self.grade} ≥ {self.min_percentage}% ({self.points} pts)"


# ─── Marks Categories ────────────────────────────────────────────────────────

class MarksCategory(models.Model):
    """
    Assessment category per course.
    e.g. Assignments (15%, 3 units), Mid Term (20%, 1 unit)
    Frontend type: MarksCategory { name, percentage, units }
    
    FIX (commit hash will show): Changed course FK from InstructorCourse to Course.
    InstructorCourse is a specific offering of a course. MarksCategories belong to
    the Course definition itself (catalog entry), not to each offering. Multiple
    InstructorCourses for the same course code should all share the same categories.
    """
    course      = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name='markscategories'
    )
    name        = models.CharField(max_length=100)
    percentage  = models.FloatField(default=0)
    units       = models.IntegerField(default=0)
    order       = models.IntegerField(default=0)

    class Meta:
        verbose_name        = 'Marks Category'
        verbose_name_plural = 'Marks Categories'
        unique_together     = ('course', 'name')
        ordering            = ['order']

    def __str__(self):
        return f"{self.course.code} | {self.name} ({self.percentage}%)"


# ─── Unit Items ───────────────────────────────────────────────────────────────

class UnitItem(models.Model):
    """
    One unit inside a category.
    e.g. Assignment-1, Quiz-2, Mid Term-1
    Frontend type: UnitItem { unitNo, passing, totalMarks, weightage, mappedCLOs?, questions? }

    mapped_clos is JSONField — CLO labels are string-based until the CLO
    table is introduced in the next phase, at which point this becomes M2M.
    """
    category    = models.ForeignKey(
        MarksCategory, on_delete=models.CASCADE, related_name='unit_items'
    )
    unit_no     = models.IntegerField()
    passing     = models.FloatField(default=5)
    total_marks = models.FloatField(default=10)
    weightage   = models.FloatField(default=0)
    mapped_clos = models.JSONField(default=list)

    class Meta:
        verbose_name        = 'Unit Item'
        verbose_name_plural = 'Unit Items'
        unique_together     = ('category', 'unit_no')
        ordering            = ['unit_no']

    def __str__(self):
        return f"{self.category.course.code} | {self.category.name} — Unit {self.unit_no}"


# ─── OBE Questions ────────────────────────────────────────────────────────────

class OBEQuestion(models.Model):
    """
    A question inside a unit, mapped to CLOs.
    Frontend types: OBEQuestion + UnitQuestion
    mapped_clos is JSONField for same reason as UnitItem.mapped_clos.
    """
    course        = models.ForeignKey(
        InstructorCourse, on_delete=models.CASCADE, related_name='obe_questions'
    )
    unit_item     = models.ForeignKey(
        UnitItem, on_delete=models.SET_NULL,
        related_name='questions', null=True, blank=True
    )
    frontend_id   = models.CharField(max_length=100)
    category_name = models.CharField(max_length=100)
    unit_no       = models.IntegerField()
    question_name = models.CharField(max_length=200)
    max_marks     = models.FloatField(default=0)
    mapped_clos   = models.JSONField(default=list)
    order         = models.IntegerField(default=0)

    class Meta:
        verbose_name        = 'OBE Question'
        verbose_name_plural = 'OBE Questions'
        unique_together     = ('course', 'frontend_id')
        ordering            = ['order']

    def __str__(self):
        return f"{self.course.code} | {self.category_name}-{self.unit_no} | {self.question_name}"


# ─── Course Students ──────────────────────────────────────────────────────────

class CourseStudent(models.Model):
    """
    A student enrolled in an instructor's course.
    reg_no is entered manually by the instructor or imported from Excel.
    No FK to Student — keeps the instructor workflow independent.
    Frontend type: CourseStudent { regNo, name, marks? }
    """
    course = models.ForeignKey(
        InstructorCourse, on_delete=models.CASCADE, related_name='students'
    )
    reg_no = models.CharField(max_length=60, db_index=True)
    name   = models.CharField(max_length=200, blank=True)
    # '' = graded normally. Absent: marks they don't have count as 0.
    # Withdrawn: grade W, left out of GPA and of attainment reports.
    RESULT_STATUS_CHOICES = [
        ('', 'Regular'),
        ('absent', 'Absent'),
        ('withdrawn', 'Withdrawn'),
    ]
    result_status = models.CharField(max_length=10, choices=RESULT_STATUS_CHOICES, blank=True, default='')

    class Meta:
        verbose_name        = 'Course Student'
        verbose_name_plural = 'Course Students'
        unique_together     = ('course', 'reg_no')
        ordering            = ['reg_no']

    def __str__(self):
        return f"{self.reg_no} — {self.name or 'Unnamed'} ({self.course.code})"


# ─── Student Marks ────────────────────────────────────────────────────────────

class StudentMark(models.Model):
    """
    One mark: student × unit_item.
    FK to UnitItem ensures marks are deleted if the unit is removed.
    Frontend key: '{categoryName}-{unitNo}' e.g. 'Assignments-1'
    """
    student   = models.ForeignKey(
        CourseStudent, on_delete=models.CASCADE, related_name='marks'
    )
    unit_item = models.ForeignKey(
        UnitItem, on_delete=models.CASCADE, related_name='student_marks'
    )
    score     = models.FloatField(default=0)

    class Meta:
        verbose_name        = 'Student Mark'
        verbose_name_plural = 'Student Marks'
        unique_together     = ('student', 'unit_item')

    def __str__(self):
        return (
            f"{self.student.reg_no} | "
            f"{self.unit_item.category.name}-{self.unit_item.unit_no} = {self.score}"
        )


# ─── OBE Student Marks ───────────────────────────────────────────────────────

class OBEStudentMark(models.Model):
    """
    One OBE mark: student × question.
    Frontend type: obeMarks: Record<regNo, Record<questionId, number>>
    """
    student  = models.ForeignKey(
        CourseStudent, on_delete=models.CASCADE, related_name='obe_marks'
    )
    question = models.ForeignKey(
        OBEQuestion, on_delete=models.CASCADE, related_name='student_marks'
    )
    score    = models.FloatField(default=0)

    class Meta:
        verbose_name        = 'OBE Student Mark'
        verbose_name_plural = 'OBE Student Marks'
        unique_together     = ('student', 'question')

    def __str__(self):
        return f"{self.student.reg_no} | {self.question.question_name} = {self.score}"


# ─── Admission Student Registry ───────────────────────────────────────────────

def term_index(season, year):
    """Terms as consecutive numbers: Spring-2023 is one before Fall-2023."""
    return 2 * int(year) + (0 if str(season).upper().startswith('SP') else 1)


def current_term_index(today=None):
    """The term running today. Spring runs February to August; September to January is Fall."""
    today = today or timezone.localdate()
    if 2 <= today.month <= 8:
        return term_index('SP', today.year)
    return term_index('FA', today.year - 1 if today.month == 1 else today.year)


def admission_term_index(reg_no):
    """The term a student was admitted in, from the batch in their reg number, or None."""
    match = re.search(r'(FA|SP|SU|SM|WI)(\d{2,4})', str(reg_no or '').upper())
    if not match:
        return None
    return term_index(match.group(1), 2000 + int(match.group(2)) % 100)


def semester_label(number):
    return {1: '1st', 2: '2nd', 3: '3rd'}.get(number, f'{number}th')


def semester_from_reg_no(reg_no, today=None):
    """
    A student's current semester ('1st'..'8th') from the batch in their reg number
    and the date, or None if the reg number has no batch. "22144-SP23" was admitted
    in Spring 2023, so in Fall 2026 it is in its 8th semester.

    Spring runs February to August; September to January is Fall. Same rule as the
    frontend's getRegNoPreview (utils/regNo.ts), so the two must change together.
    """
    start = admission_term_index(reg_no)
    if start is None:
        return None
    return semester_label(max(1, min(current_term_index(today) - start + 1, 8)))


class AdmissionStudent(models.Model):
    """
    Students registered through the Admission dashboard.
    Separate from the auth Student model — this is the university
    student registry managed by the admission officer.

    Frontend type:
    { regNo, name, departmentId, programId, batch: 'Spring'|'Summer'|'Fall' }
    """
    BATCH_CHOICES = [
        ('Spring', 'Spring'),
        ('Summer', 'Summer'),
        ('Fall',   'Fall'),
    ]
    SEMESTER_CHOICES = [
        ('1st', '1st'), ('2nd', '2nd'), ('3rd', '3rd'), ('4th', '4th'),
        ('5th', '5th'), ('6th', '6th'), ('7th', '7th'), ('8th', '8th'),
    ]

    reg_no     = models.CharField(max_length=60, unique=True)
    name       = models.CharField(max_length=200)
    email      = models.EmailField(blank=True, default='')
    department = models.ForeignKey(
        Department, on_delete=models.PROTECT,
        related_name='admission_students'
    )
    program    = models.ForeignKey(
        Program, on_delete=models.PROTECT,
        related_name='admission_students'
    )
    batch      = models.CharField(max_length=10, choices=BATCH_CHOICES, default='Fall')
    # Only used for a reg number with no batch in it; see current_semester.
    semester   = models.CharField(max_length=10, choices=SEMESTER_CHOICES, default='1st')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def current_semester(self):
        return semester_from_reg_no(self.reg_no) or self.semester

    class Meta:
        verbose_name        = 'Admission Student'
        verbose_name_plural = 'Admission Students'
        ordering            = ['reg_no']

    def __str__(self):
        return f"{self.reg_no} — {self.name} ({self.program.code}, {self.batch})"


# ─── Dept Admin Profile ───────────────────────────────────────────────────────

class DeptAdminProfile(models.Model):
    user        = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='dept_admin_profile'
    )
    employee_id = models.CharField(max_length=50, unique=True, blank=True)
    department  = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='dept_admins'
    )

    class Meta:
        verbose_name        = 'Dept Admin Profile'
        verbose_name_plural = 'Dept Admin Profiles'

    def __str__(self):
        return f"{self.user.username} — Admin @ {self.department.name}"


# ─── Admission Officer Profile ────────────────────────────────────────────────

class AdmissionProfile(models.Model):
    user        = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='admission_profile'
    )
    employee_id = models.CharField(max_length=50, unique=True, blank=True)
    department  = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='admission_officers'
    )

    class Meta:
        verbose_name        = 'Admission Profile'
        verbose_name_plural = 'Admission Profiles'

    def __str__(self):
        return f"{self.user.username} — Admission @ {self.department.name}"


# ─── Course Assignment (Dept Admin assigns instructor to course+program) ───────

class CourseAssignment(models.Model):
    """
    Junction table: one instructor teaches one course for one program.
    Compound key (instructor, course, program) is unique — no collisions.
    This decouples the course catalog from active teaching instances.
    """
    instructor = models.ForeignKey(
        InstructorProfile, on_delete=models.CASCADE, related_name='course_assignments'
    )
    course     = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name='assignments'
    )
    program    = models.ForeignKey(
        Program, on_delete=models.SET_NULL,
        related_name='course_assignments', null=True, blank=True
    )
    assigned_by   = models.ForeignKey(
        DeptAdminProfile, on_delete=models.SET_NULL,
        related_name='assignments_made', null=True, blank=True
    )
    # Term this assignment is for — e.g. 'Fall-2024'. Blank = current/ongoing
    # default assignment (legacy behavior, kept for backward compatibility).
    academic_year = models.CharField(max_length=20, blank=True, default='')
    created_at    = models.DateTimeField(auto_now_add=True)
    updated_at    = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Course Assignment'
        verbose_name_plural = 'Course Assignments'
        # Same teacher CAN teach the same course+program again in a new term —
        # academic_year makes each term's assignment a distinct row.
        unique_together     = ('instructor', 'course', 'program', 'academic_year')
        ordering            = ['course__code']

    def __str__(self):
        prog = self.program.code if self.program else 'All'
        return f"{self.instructor.user.username} → {self.course.code} ({prog})"


# ─── Semester Plan ────────────────────────────────────────────────────────────

class SemesterPlan(models.Model):
    SEMESTER_CHOICES = [
        ('1st','1st'),('2nd','2nd'),('3rd','3rd'),('4th','4th'),
        ('5th','5th'),('6th','6th'),('7th','7th'),('8th','8th'),
    ]

    program      = models.ForeignKey(
        Program, on_delete=models.CASCADE, related_name='semester_plans'
    )
    semester     = models.CharField(max_length=10, choices=SEMESTER_CHOICES)
    course_codes = models.JSONField(default=list)
    updated_by   = models.ForeignKey(
        DeptAdminProfile, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='semester_plans'
    )
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name        = 'Semester Plan'
        verbose_name_plural = 'Semester Plans'
        unique_together     = ('program', 'semester')
        ordering            = ['program__code', 'semester']

    def __str__(self):
        return f"{self.program.code} — Semester {self.semester} ({len(self.course_codes)} courses)"


# ─── Final Result (Permanent Transcript Record) ─────────────────────────────
#
# Snapshot taken when a course is "closed" at semester end.
# This is the permanent academic record — independent of the live gradebook.
# If a teacher later changes subjects, gets reassigned, or the InstructorCourse
# is archived, FinalResult rows are untouched. Transcripts always read from here
# for closed terms.

class FinalResult(models.Model):
    student_reg_no   = models.CharField(max_length=60, db_index=True)
    student_name     = models.CharField(max_length=200)
    course_code      = models.CharField(max_length=30, db_index=True)
    course_title      = models.CharField(max_length=200)
    instructor_name  = models.CharField(max_length=200)   # snapshot — not FK, survives instructor reassignment
    department       = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name='final_results'
    )
    program          = models.ForeignKey(
        Program, on_delete=models.PROTECT, null=True, blank=True, related_name='final_results'
    )
    academic_year    = models.CharField(max_length=20, blank=True)   # e.g. 'Fall-2024'
    semester         = models.CharField(max_length=10, blank=True)
    credit_hours     = models.IntegerField(default=3)
    final_percentage = models.FloatField(default=0.0)
    grade_letter     = models.CharField(max_length=5, blank=True)
    grade_points     = models.FloatField(default=0.0)
    clo_attainments  = models.JSONField(default=dict)   # snapshot: { "CLO-1": 78.5, ... }
    source_course    = models.ForeignKey(
        InstructorCourse, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='final_results'
    )
    finalized_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Final Result'
        verbose_name_plural = 'Final Results'
        unique_together     = ('student_reg_no', 'course_code', 'academic_year')
        ordering            = ['-finalized_at']

    def __str__(self):
        return f"{self.student_reg_no} — {self.course_code} ({self.academic_year}): {self.grade_letter}"


# ─── Surveys (indirect assessment) ───────────────────────────────────────────
#
# The forms run in Microsoft Forms; QA uploads the downloaded responses. The
# questions and the framework's default mappings are in core/surveys.py.

SURVEY_FORM_CHOICES = [
    ('internship', 'Internship Feedback'),
    ('exit',       'Graduating (Exit) Survey'),
    ('alumni',     'Alumni Survey'),
    ('employer',   'Employer Survey'),
]


class SurveyMapping(models.Model):
    """QA's change to the framework's mapping of a question: target is a GA id or a PO code."""
    program     = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='survey_mappings')
    form_type   = models.CharField(max_length=20, choices=SURVEY_FORM_CHOICES)
    question_no = models.PositiveSmallIntegerField()
    target      = models.CharField(max_length=30, blank=True)

    class Meta:
        unique_together = ('program', 'form_type', 'question_no')
        ordering        = ['form_type', 'question_no']


class SurveyQuestionText(models.Model):
    """QA's wording of a survey question. A department's programs share one form, so one wording each."""
    department  = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='survey_question_texts')
    form_type   = models.CharField(max_length=20, choices=SURVEY_FORM_CHOICES)
    question_no = models.PositiveSmallIntegerField()
    text        = models.CharField(max_length=500)

    class Meta:
        unique_together = ('department', 'form_type', 'question_no')
        ordering        = ['form_type', 'question_no']


class SurveyUpload(models.Model):
    """
    One downloaded response file. Each response has its own year, so a file can
    cover several years; a new file replaces the responses of the years it has.
    """
    department       = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='survey_uploads')
    form_type        = models.CharField(max_length=20, choices=SURVEY_FORM_CHOICES)
    # The year given for rows without one of their own, if any.
    year             = models.PositiveSmallIntegerField(null=True, blank=True)
    file_name        = models.CharField(max_length=255, blank=True)
    # {program code: {question no: target}} as mapped when uploaded, so changing a
    # mapping later leaves past results as they were.
    mapping_snapshot = models.JSONField(default=dict)
    uploaded_by      = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='survey_uploads')
    uploaded_at      = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering        = ['form_type', '-uploaded_at']

    def __str__(self):
        return f"{self.get_form_type_display()} {self.year}"


class SurveyResponse(models.Model):
    """One respondent. Seen by QA and department admins only."""
    upload            = models.ForeignKey(SurveyUpload, on_delete=models.CASCADE, related_name='responses')
    # None when the form's Program answer names no programme ("Unknown"): such a
    # response counts in batch and department totals, not in any programme's.
    program           = models.ForeignKey(Program, on_delete=models.PROTECT, related_name='survey_responses', null=True, blank=True)
    ratings           = models.JSONField(default=dict)   # {question no: 1..5}
    year              = models.PositiveSmallIntegerField(db_index=True)   # e.g. 2026 from "Summer 2026"
    period            = models.CharField(max_length=40, blank=True)        # as written in the file
    reg_no            = models.CharField(max_length=60, blank=True)
    batch             = models.CharField(max_length=10, blank=True, db_index=True)   # 'SP23'
    section           = models.CharField(max_length=30, blank=True)
    graduation_year   = models.PositiveSmallIntegerField(null=True, blank=True)
    respondent_name   = models.CharField(max_length=200, blank=True)
    respondent_email  = models.CharField(max_length=254, blank=True)
    supervisor_name   = models.CharField(max_length=200, blank=True)
    employee_name     = models.CharField(max_length=200, blank=True)
    designation       = models.CharField(max_length=200, blank=True)
    organization      = models.CharField(max_length=200, blank=True)
    organization_type = models.CharField(max_length=60, blank=True)
    working_since     = models.CharField(max_length=60, blank=True)
    employment_status = models.CharField(max_length=40, blank=True)   # Employed, Freelancer, Entrepreneur, Unemployed
    comment           = models.TextField(blank=True)
    submitted_at      = models.CharField(max_length=40, blank=True)

    class Meta:
        ordering = ['id']


class SurveyRecipients(models.Model):
    """
    How many people a survey was sent to, for one group of its report (a batch,
    a programme or a graduation year), entered by QA. Reports show responses out
    of this; without it they fall back to the students counted from admissions.
    """
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='survey_recipients')
    form_type  = models.CharField(max_length=20)
    group_key  = models.CharField(max_length=20)
    count      = models.PositiveIntegerField()

    class Meta:
        unique_together = ('department', 'form_type', 'group_key')
