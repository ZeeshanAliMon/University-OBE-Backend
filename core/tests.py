from django.test import TestCase
from rest_framework.test import APIRequestFactory, force_authenticate

from core.models import (
    User, Department, Program, Course, InstructorProfile,
    CourseAssignment, MarksCategory, UnitItem,
)
from core.views import InstructorCourseView


class InstructorCourseCategoriesRegressionTest(TestCase):
    """
    Regression test for: AttributeError - Cannot find 'categories' on
    InstructorCourse object, 'categories__unit_items__questions' is an
    invalid parameter to prefetch_related().

    MarksCategory.course was repointed from InstructorCourse to Course
    (migration 0011) so marking structures are shared across every
    instructor/term teaching the same catalog course. This broke the
    InstructorCourseView GET endpoint, which still assumed a direct
    'categories' relation on InstructorCourse. Fixed by adding
    InstructorCourse.catalog_course and routing category/unit access
    through it everywhere (views.prefetch_instructor_course,
    InstructorCourseSerializer.get_categories/get_unitsData, the POST
    sync handler, the student dashboard endpoint, and the close-course
    validation gate).
    """

    def setUp(self):
        self.dept = Department.objects.create(dept_id='CS', name='Computer Science')
        self.program = Program.objects.create(code='CS', name='Computer Science', department=self.dept)
        self.course = Course.objects.create(
            code='CS12', title='Course Ali', department=self.dept,
            program=self.program, credit_hours=3,
        )
        cat = MarksCategory.objects.create(
            course=self.course, name='Assignment', percentage=30, units=1, order=0
        )
        UnitItem.objects.create(category=cat, unit_no=1, total_marks=10, weightage=100, passing=5)

        self.user = User.objects.create(
            username='teacher@mon.com', email='teacher@mon.com', role='instructor'
        )
        self.profile = InstructorProfile.objects.create(
            user=self.user, employee_id='TEAHCS', designation='Lecturer', department=self.dept
        )
        CourseAssignment.objects.create(
            instructor=self.profile, course=self.course, program=self.program,
            academic_year='Fall-2026',
        )
        self.factory = APIRequestFactory()
        self.view = InstructorCourseView.as_view()

    def test_get_does_not_raise_and_includes_categories(self):
        request = self.factory.get('/api/instructor/courses/')
        force_authenticate(request, user=self.user)
        request.user = self.user

        response = self.view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        ic_data = response.data[0]
        self.assertEqual(ic_data['categories'][0]['name'], 'Assignment')
        self.assertIn('Assignment', ic_data['unitsData'])
        self.assertEqual(ic_data['unitsData']['Assignment'][0]['totalMarks'], 10)

    def test_post_sync_persists_categories_via_catalog_course(self):
        payload = {
            "courses": [{
                "id": "course-new-SE10-TEAHCS-cs",
                "code": "SE10",
                "title": "Software Design",
                "courseType": "Theory",
                "departmentId": "CS",
                "programId": "cs",
                "creditHours": 3,
                "cloCount": 4,
                "academicYear": "Fall-2026",
                "selectedGradingSystem": "ready1",
                "customGradingSystem": [],
                "categories": [{"name": "Quiz", "percentage": 100, "units": 1}],
                "unitsData": {
                    "Quiz": [{"unitNo": 1, "passing": 5, "totalMarks": 10, "weightage": 100, "mappedCLOs": []}]
                },
                "students": [],
                "obeQuestions": [],
            }]
        }
        request = self.factory.post('/api/instructor/courses/', payload, format='json')
        force_authenticate(request, user=self.user)
        request.user = self.user

        response = self.view(request)

        self.assertEqual(response.status_code, 200)
        saved = response.data[0]
        self.assertEqual(saved['categories'][0]['name'], 'Quiz')
        self.assertEqual(saved['unitsData']['Quiz'][0]['totalMarks'], 10)


class AuditRegressionTests(TestCase):
    """
    Regressions from the code audit: roster syncs must never delete marks,
    an older copy of a course must not overwrite newer marks, teachers see
    their latest term by date, GA reports use questions passed, and the
    smaller fixes (CLO ownership, per-term unassign, custom grade ranges,
    marks in omitted categories).
    """

    def setUp(self):
        from core.models import (
            InstructorCourse, CourseStudent, StudentMark, OBEQuestion,
            OBEStudentMark, CLO, GraduateAttribute, DeptAdminProfile,
        )
        self.dept = Department.objects.create(dept_id='CS', name='Computer Science')
        self.program = Program.objects.create(code='CS', name='Computer Science', department=self.dept)
        self.course = Course.objects.create(code='CS12', title='Course', department=self.dept,
                                            program=self.program, credit_hours=3)
        self.cat = MarksCategory.objects.create(course=self.course, name='Quiz', percentage=100, units=1, order=0)
        self.unit = UnitItem.objects.create(category=self.cat, unit_no=1, total_marks=10, weightage=100, passing=5)
        self.ua = User.objects.create(username='a@x.com', email='a@x.com', role='instructor')
        self.pa = InstructorProfile.objects.create(user=self.ua, employee_id='EA', department=self.dept)
        self.ub = User.objects.create(username='b@x.com', email='b@x.com', role='instructor')
        InstructorProfile.objects.create(user=self.ub, employee_id='EB', department=self.dept)
        self.ic = InstructorCourse.objects.create(
            frontend_id='ic-a', instructor=self.pa, code='CS12', title='Course',
            department=self.dept, program=self.program, catalog_course=self.course,
            academic_year='Fall-2024',
        )
        self.qa = User.objects.create(username='qa@x.com', email='qa@x.com', role='qa')
        self.da = User.objects.create(username='da@x.com', email='da@x.com', role='dept_admin')
        DeptAdminProfile.objects.create(user=self.da, employee_id='DA1', department=self.dept)
        self.ga = GraduateAttribute.objects.create(ga_id='CS1', name='Knowledge', department=self.dept, program=self.program)
        CLO.objects.create(course=self.ic, code='CLO-1', mapped_ga=self.ga, order=1)
        self.q = OBEQuestion.objects.create(course=self.ic, unit_item=self.unit, frontend_id='q1', category_name='Quiz',
                                            unit_no=1, question_name='Q1', max_marks=10, mapped_clos=['CLO-1'])
        # R1 passed the GA question (8/10), R2 failed it (2/10), R3 has no marks at all.
        self.r1 = CourseStudent.objects.create(course=self.ic, reg_no='R1', name='One')
        self.r2 = CourseStudent.objects.create(course=self.ic, reg_no='R2', name='Two')
        self.r3 = CourseStudent.objects.create(course=self.ic, reg_no='R3', name='Three')
        StudentMark.objects.create(student=self.r1, unit_item=self.unit, score=8)
        OBEStudentMark.objects.create(student=self.r1, question=self.q, score=8)
        OBEStudentMark.objects.create(student=self.r2, question=self.q, score=2)
        self.CourseStudent = CourseStudent

    def client_for(self, user):
        from rest_framework.test import APIClient
        c = APIClient()
        c.force_authenticate(user=user)
        return c

    def roster(self):
        return sorted(self.CourseStudent.objects.filter(course=self.ic).values_list('reg_no', flat=True))

    # ── Roster syncs never delete marks ──────────────────────────────────────
    def test_empty_roster_sync_keeps_students_with_marks(self):
        r = self.client_for(self.da).post('/api/admin/enroll/', {'courseId': 'ic-a', 'students': []}, format='json')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(self.roster(), ['R1', 'R2'])          # R3 had no marks -> removed
        self.assertEqual(sorted(r.data['kept']), ['R1', 'R2'])

    def test_roster_sync_matches_reg_no_ignoring_case_and_spaces(self):
        r = self.client_for(self.da).post('/api/admin/enroll/', {'courseId': 'ic-a', 'students': [
            {'regNo': ' r1 ', 'name': 'One'}, {'regNo': 'r2', 'name': 'Two'}, {'regNo': 'R3', 'name': 'Three'}]},
            format='json')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(self.roster(), ['R1', 'R2', 'R3'])     # no duplicates, nothing deleted
        self.assertEqual(r.data['enrolled'], [])

    def test_single_unenroll_refuses_student_with_marks(self):
        c = self.client_for(self.da)
        self.assertEqual(c.delete('/api/admin/enroll/', {'courseId': 'ic-a', 'regNo': 'r1'}, format='json').status_code, 400)
        self.assertEqual(c.delete('/api/admin/enroll/', {'courseId': 'ic-a', 'regNo': 'r3'}, format='json').status_code, 204)
        self.assertEqual(self.roster(), ['R1', 'R2'])

    # ── An older copy can't overwrite newer marks ────────────────────────────
    def _save(self, version, mark):
        payload = {'courses': [{
            'id': 'ic-a', 'code': 'CS12', 'title': 'Course', 'courseType': 'Theory',
            'departmentId': 'CS', 'programId': 'cs', 'academicYear': 'Fall-2024',
            'selectedGradingSystem': 'ready1', 'customGradingSystem': [],
            'categories': [{'name': 'Quiz', 'percentage': 100, 'units': 1}],
            'unitsData': {'Quiz': [{'unitNo': 1, 'passing': 5, 'totalMarks': 10, 'weightage': 100, 'mappedCLOs': []}]},
            'students': [{'regNo': 'R1', 'name': 'One', 'marks': {'Quiz-1': mark}}],
            'obeQuestions': [{'id': 'q1', 'categoryName': 'Quiz', 'unitNo': 1, 'questionName': 'Q1',
                              'maxMarks': 10, 'mappedCLOs': ['CLO-1']}],
        }]}
        if version:
            payload['courses'][0]['updatedAt'] = version
        return self.client_for(self.ua).post('/api/instructor/courses/', payload, format='json')

    def test_stale_save_is_refused_and_current_save_accepted(self):
        old_version = self.client_for(self.ua).get('/api/instructor/courses/').data[0]['updatedAt']
        first = self._save(old_version, 9)                     # tab A saves with the current version
        self.assertEqual(first.status_code, 200, first.content)
        stale = self._save(old_version, 1)                     # tab B still holds the old version
        self.assertEqual(stale.status_code, 400, stale.content)
        self.assertTrue(stale.data['errors'][0].get('stale'))
        self.assertEqual(self.r1.marks.get(unit_item=self.unit).score, 9)
        again = self._save(first.data[0]['updatedAt'], 7)      # tab A again, with the version it got back
        self.assertEqual(again.status_code, 200, again.content)
        self.assertEqual(self.r1.marks.get(unit_item=self.unit).score, 7)

    # ── Teachers see what they haven't handed in, whatever the term ──────────
    def test_teacher_keeps_unsubmitted_course_when_new_term_starts(self):
        from core.models import InstructorCourse
        InstructorCourse.objects.create(
            frontend_id='ic-new', instructor=self.pa, code='CS12', title='Course',
            department=self.dept, program=self.program, catalog_course=self.course,
            academic_year='Spring-2025',
        )
        r = self.client_for(self.ua).get('/api/instructor/courses/')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual({c['academicYear'] for c in r.data}, {'Fall-2024', 'Spring-2025'})

    # ── Submitting final marks ───────────────────────────────────────────────
    def _mark_absent(self, reg_no='R3', result_status='absent'):
        return self.client_for(self.ua).patch('/api/instructor/courses/ic-a/student-status/',
                                              {'regNo': reg_no, 'resultStatus': result_status}, format='json')

    def _submit(self, **body):
        return self.client_for(self.ua).post('/api/instructor/courses/ic-a/submit/', body, format='json')

    def _second_quiz(self):
        """Course now sets 2 quizzes; returns the second one's unit."""
        self.cat.units = 2
        self.cat.save()
        self.unit.weightage = 50
        self.unit.save()
        return UnitItem.objects.create(category=self.cat, unit_no=2, total_marks=10, weightage=50, passing=5)

    def test_missing_mark_blocks_until_student_marked_absent(self):
        r = self._submit()
        self.assertEqual(r.status_code, 400, r.content)
        self.assertEqual(r.data['missing'], [{'regNo': 'R3', 'name': 'Three', 'items': ['Quiz 1']}])
        self.assertEqual(self._mark_absent().status_code, 200)
        self.assertEqual(self._submit().status_code, 200)

    def test_quiz_nobody_was_marked_in_warns_and_can_be_accepted(self):
        self._second_quiz()
        self._mark_absent()
        c = self.client_for(self.ua)
        check = c.get('/api/instructor/courses/ic-a/submit/').data
        self.assertEqual(check['missing'], [])
        self.assertEqual(len(check['warnings']), 1)
        self.assertIn('Quiz 2', check['warnings'][0])
        self.assertEqual(self._submit().status_code, 409)                    # not accepted yet
        self.assertEqual(self._submit(acknowledgeWarnings=True).status_code, 200)
        self.ic.refresh_from_db()
        self.assertIn('Quiz 2', self.ic.submission_warnings[0])

    def test_student_missing_one_quiz_others_have_blocks(self):
        from core.models import StudentMark
        quiz2 = self._second_quiz()
        self._mark_absent()
        StudentMark.objects.create(student=self.r1, unit_item=quiz2, score=7)
        check = self.client_for(self.ua).get('/api/instructor/courses/ic-a/submit/').data
        self.assertEqual(check['warnings'], [])
        self.assertEqual(check['missing'], [{'regNo': 'R2', 'name': 'Two', 'items': ['Quiz 2']}])

    def test_all_zero_quiz_counts_as_not_marked(self):
        from core.models import StudentMark
        quiz2 = self._second_quiz()
        self._mark_absent()
        for s in (self.r1, self.r2):
            StudentMark.objects.create(student=s, unit_item=quiz2, score=0)
        check = self.client_for(self.ua).get('/api/instructor/courses/ic-a/submit/').data
        self.assertEqual(len(check['warnings']), 1)

    def _save_question_mark(self, reg_no, score):
        payload = {'courses': [{
            'id': 'ic-a', 'code': 'CS12', 'title': 'Course', 'courseType': 'Theory',
            'departmentId': 'CS', 'programId': 'cs', 'academicYear': 'Fall-2024',
            'categories': [{'name': 'Quiz', 'percentage': 100, 'units': 1}],
            'unitsData': {'Quiz': [{'unitNo': 1, 'passing': 5, 'totalMarks': 10, 'weightage': 100, 'mappedCLOs': []}]},
            'students': [],
            'obeQuestions': [{'id': 'q1', 'categoryName': 'Quiz', 'unitNo': 1, 'questionName': 'Q1',
                              'maxMarks': 10, 'mappedCLOs': ['CLO-1']}],
            'obeMarks': {reg_no: {'q1': score}},
        }]}
        return self.client_for(self.ua).post('/api/instructor/courses/', payload, format='json')

    def test_cleared_cell_removes_the_mark_and_blocks_submitting(self):
        from core.models import OBEStudentMark
        self.assertEqual(self._save_question_mark('R2', None).status_code, 200)
        self.assertFalse(OBEStudentMark.objects.filter(student=self.r2).exists())
        self.assertTrue(OBEStudentMark.objects.filter(student=self.r1).exists())     # others untouched
        self._mark_absent()
        check = self.client_for(self.ua).get('/api/instructor/courses/ic-a/submit/').data
        self.assertEqual(check['missing'], [{'regNo': 'R2', 'name': 'Two', 'items': ['Quiz 1']}])

    def test_typed_zero_is_a_real_mark(self):
        self.assertEqual(self._save_question_mark('R3', 0).status_code, 200)
        self.assertEqual(self.r3.obe_marks.get(question=self.q).score, 0)
        check = self.client_for(self.ua).get('/api/instructor/courses/ic-a/submit/').data
        self.assertEqual(check['missing'], [])

    def test_submitted_course_is_read_only_and_moves_to_past_courses(self):
        self._mark_absent()
        self.assertEqual(self._submit().status_code, 200)
        c = self.client_for(self.ua)
        self.assertEqual(c.get('/api/instructor/courses/').data, [])
        past = c.get('/api/instructor/past-courses/').data
        self.assertEqual([(p['id'], p['state']) for p in past], [('ic-a', 'submitted')])
        self.assertEqual({s['regNo']: s['grade'] for s in past[0]['students']}['R1'], self._grade_of_r1())
        # Every way a teacher could still change it is refused.
        self.assertEqual(self._save(None, 1).status_code, 400)
        self.assertEqual(self.r1.marks.get(unit_item=self.unit).score, 8)
        self.assertEqual(self._mark_absent('R2').status_code, 400)
        self.assertEqual(self._submit().status_code, 400)
        self.assertEqual(c.post('/api/instructor/courses/ic-a/students/',
                                {'students': [{'regNo': 'R9', 'name': 'Nine'}]}, format='json').status_code, 400)
        self.assertEqual(c.post('/api/instructor/courses/ic-a/clos/', {'code': 'CLO-9'}, format='json').status_code, 400)
        self.assertEqual(c.delete('/api/instructor/courses/ic-a/').status_code, 400)
        # The admin can't change the roster under it either.
        self.assertEqual(self.client_for(self.da).post('/api/admin/enroll/', {'courseId': 'ic-a', 'students': []},
                                                       format='json').status_code, 400)

    def test_past_course_detail_has_everything_but_only_once_handed_in(self):
        c = self.client_for(self.ua)
        url = '/api/instructor/past-courses/ic-a/'
        self.assertEqual(c.get(url).status_code, 404)                        # still a current course
        self._mark_absent()
        self._submit()
        data = c.get(url).data
        self.assertEqual(data['code'], 'CS12')
        self.assertEqual(data['categories'][0]['name'], 'Quiz')
        self.assertEqual(data['obeMarks']['R1'], {'q1': 8})
        self.assertEqual(data['clos'][0]['code'], 'CLO-1')
        self.assertIsNotNone(data['submittedAt'])
        self.assertEqual(self.client_for(self.ub).get(url).status_code, 404)  # another teacher's

    def _grade_of_r1(self):
        from core.views import _get_grade, _sheet_course_total
        return _get_grade(_sheet_course_total(self.r1)['total'], self.ic)[0]

    def test_other_teacher_cannot_submit(self):
        c = self.client_for(self.ub)
        self.assertEqual(c.post('/api/instructor/courses/ic-a/submit/', {}, format='json').status_code, 404)
        self.assertEqual(c.patch('/api/instructor/courses/ic-a/student-status/',
                                 {'regNo': 'R3', 'resultStatus': 'absent'}, format='json').status_code, 404)

    def test_admin_sends_back_with_note_and_teacher_can_edit_again(self):
        self._mark_absent()
        self._submit()
        admin = self.client_for(self.da)
        self.assertEqual(admin.post('/api/admin/return-course/', {'courseId': 'ic-a'}, format='json').status_code, 400)
        r = admin.post('/api/admin/return-course/', {'courseId': 'ic-a', 'note': 'Quiz 1 looks wrong'}, format='json')
        self.assertEqual(r.status_code, 200, r.content)
        teacher = self.client_for(self.ua).get('/api/instructor/courses/').data
        self.assertEqual(teacher[0]['returnNote'], 'Quiz 1 looks wrong')
        self.assertIsNone(teacher[0]['submittedAt'])
        self.assertEqual(self._save(teacher[0]['updatedAt'], 9).status_code, 200)
        self.assertEqual(self._submit().status_code, 200)
        self.ic.refresh_from_db()
        self.assertEqual(self.ic.return_note, '')

    def test_other_department_admin_cannot_send_back(self):
        from core.models import DeptAdminProfile
        other = Department.objects.create(dept_id='EE', name='Electrical')
        u = User.objects.create(username='ee@x.com', email='ee@x.com', role='dept_admin')
        DeptAdminProfile.objects.create(user=u, employee_id='DA2', department=other)
        self._mark_absent()
        self._submit()
        r = self.client_for(u).post('/api/admin/return-course/', {'courseId': 'ic-a', 'note': 'x'}, format='json')
        self.assertEqual(r.status_code, 403)

    def test_finalize_without_submission_needs_explicit_override(self):
        admin = self.client_for(self.da)
        r = admin.post('/api/admin/finalize-course/', {'courseId': 'ic-a'}, format='json')
        self.assertEqual(r.status_code, 409, r.content)
        self.assertEqual(r.data['code'], 'not_submitted')
        self.ic.refresh_from_db()
        self.assertEqual(self.ic.status, 'active')
        r = admin.post('/api/admin/finalize-course/', {'courseId': 'ic-a', 'overrideNotSubmitted': True}, format='json')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(self.client_for(self.ua).get('/api/instructor/past-courses/').data[0]['state'], 'finalized')

    def test_finalized_course_cannot_be_sent_back(self):
        self._mark_absent()
        self._submit()
        admin = self.client_for(self.da)
        self.assertEqual(admin.post('/api/admin/finalize-course/', {'courseId': 'ic-a'}, format='json').status_code, 200)
        r = admin.post('/api/admin/return-course/', {'courseId': 'ic-a', 'note': 'x'}, format='json')
        self.assertEqual(r.status_code, 400)

    def test_admin_previews_results_as_finalizing_will_write_them(self):
        from core.models import FinalResult
        self._mark_absent('R2', 'withdrawn')
        self._mark_absent('R3', 'absent')
        self.assertEqual(self._submit().status_code, 200)
        admin = self.client_for(self.da)
        r = admin.get('/api/admin/course-results/', {'courseId': 'ic-a'})
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.data['categories'], [{'name': 'Quiz', 'percentage': 100.0}])
        rows = {s['regNo']: s for s in r.data['students']}
        self.assertEqual((rows['R1']['total'], rows['R1']['categories']), (80.0, {'Quiz': 80.0}))
        self.assertEqual(rows['R2']['grade'], 'W')
        self.assertEqual(r.data['summary']['graded'], 2)
        clo = r.data['clos'][0]
        self.assertEqual((clo['code'], clo['mappedGA'], clo['studentsAttained'], clo['studentCount']), ('CLO-1', 'CS1', 1, 2))
        # Read-only: looking changes nothing, and finalizing writes the grades shown.
        self.ic.refresh_from_db()
        self.assertEqual(self.ic.status, 'active')
        self.assertEqual(admin.post('/api/admin/finalize-course/', {'courseId': 'ic-a'}, format='json').status_code, 200)
        written = {f.student_reg_no: f.grade_letter for f in FinalResult.objects.all()}
        self.assertEqual(written, {s: rows[s]['grade'] for s in rows})
        self.assertEqual(admin.get('/api/admin/course-results/', {'courseId': 'ic-a'}).data['status'], 'closed')

    def test_course_results_only_for_own_department(self):
        from core.models import DeptAdminProfile
        other = Department.objects.create(dept_id='EE', name='Electrical')
        u = User.objects.create(username='ee@x.com', email='ee@x.com', role='dept_admin')
        DeptAdminProfile.objects.create(user=u, employee_id='DA2', department=other)
        self.assertEqual(self.client_for(u).get('/api/admin/course-results/', {'courseId': 'ic-a'}).status_code, 404)
        self.assertEqual(self.client_for(self.ua).get('/api/admin/course-results/', {'courseId': 'ic-a'}).status_code, 403)
        self.assertEqual(self.client_for(self.qa).get('/api/admin/course-results/', {'courseId': 'ic-a'}).status_code, 200)

    def test_closed_courses_are_listed_and_opened_for_own_department_only(self):
        from core.models import DeptAdminProfile
        self.assertEqual(self.client_for(self.da).get('/api/admin/closed-courses/').data, [])
        self.assertEqual(self.client_for(self.da).get('/api/admin/closed-courses/ic-a/').status_code, 404)  # not closed yet

        self._mark_absent('R3', 'absent')
        self.assertEqual(self._submit().status_code, 200)
        self.assertEqual(self.client_for(self.da).post('/api/admin/finalize-course/', {'courseId': 'ic-a'},
                                                       format='json').status_code, 200)
        listed = self.client_for(self.da).get('/api/admin/closed-courses/').data
        self.assertEqual([c['id'] for c in listed], ['ic-a'])
        self.assertEqual(listed[0]['students'], 3)
        detail = self.client_for(self.da).get('/api/admin/closed-courses/ic-a/')
        self.assertEqual(detail.status_code, 200)
        self.assertEqual((detail.data['id'], detail.data['status']), ('ic-a', 'closed'))
        self.assertEqual(len(detail.data['students']), 3)
        # Nobody changes a closed course, the department included.
        self.assertEqual(self.client_for(self.da).post('/api/instructor/courses/ic-a/clos/', {'code': 'CLO-9'},
                                                       format='json').status_code, 400)

        other = Department.objects.create(dept_id='EE', name='Electrical')
        u = User.objects.create(username='ee@x.com', email='ee@x.com', role='dept_admin')
        DeptAdminProfile.objects.create(user=u, employee_id='DA2', department=other)
        self.assertEqual(self.client_for(u).get('/api/admin/closed-courses/').data, [])
        self.assertEqual(self.client_for(u).get('/api/admin/closed-courses/ic-a/').status_code, 404)
        self.assertEqual(self.client_for(self.ua).get('/api/admin/closed-courses/ic-a/').status_code, 403)
        self.assertEqual(self.client_for(self.qa).get('/api/admin/closed-courses/ic-a/').status_code, 200)

    def test_withdrawn_student_gets_w_and_leaves_gpa_and_reports(self):
        from core.models import FinalResult, Student
        self._mark_absent('R2', 'withdrawn')
        self._mark_absent('R3', 'absent')
        self.assertEqual(self._submit().status_code, 200)
        # R1 passed, R3 absent with no marks is skipped, R2 withdrawn is out -> 100%, not 50%.
        ga = self.client_for(self.qa).get('/api/reports/program-ga-attainment/?programId=cs').data['attributes'][0]
        self.assertEqual(ga['averageAttainment'], 100.0)
        attainment = self.client_for(self.qa).get('/api/reports/course-attainment/?courseCode=CS12&programId=cs').data
        self.assertEqual(attainment['classSize'], 2)                         # R1 and R3

        self.assertEqual(self.client_for(self.da).post('/api/admin/finalize-course/', {'courseId': 'ic-a'},
                                                       format='json').status_code, 200)
        w = FinalResult.objects.get(student_reg_no='R2')
        self.assertEqual((w.grade_letter, w.grade_points, w.clo_attainments), ('W', 0.0, []))
        self.assertEqual(FinalResult.objects.get(student_reg_no='R3').grade_letter, 'F')

        su = User.objects.create(username='r2@x.com', email='r2@x.com', role='student')
        Student.objects.create(user=su, reg_no='R2', program=self.program, department=self.dept)
        courses = self.client_for(su).get('/api/student/courses/').data
        self.assertEqual(courses[0]['grade'], 'W')

    # ── GA reports use questions passed and skip unmarked students ───────────
    def test_program_ga_uses_questions_passed_and_skips_unmarked(self):
        r = self.client_for(self.qa).get('/api/reports/program-ga-attainment/?programId=cs')
        self.assertEqual(r.status_code, 200, r.content)
        ga = [a for a in r.data['attributes'] if a['id'] == 'CS1'][0]
        # R1 passed (100%), R2 failed (0%); R3 has no marks and is left out -> course score 50%,
        # not 33.3%, so the one course attains and the GA score is 100%.
        self.assertEqual(ga['contributingCourses'][0]['score'], 50.0)
        self.assertEqual(ga['averageAttainment'], 100.0)
        self.assertEqual(ga['contributingCourses'][0]['code'], 'CS12')

    def test_program_ga_term_filter(self):
        url = '/api/reports/program-ga-attainment/?programId=cs'
        self.assertEqual(self.client_for(self.qa).get(url + '&termsOnly=1').data['terms'], ['Fall-2024'])
        r = self.client_for(self.qa).get(url + '&term=Fall-2024').data
        self.assertEqual((r['term'], [a['id'] for a in r['attributes']]), ('Fall-2024', ['CS1']))
        self.assertEqual(r['attributes'][0]['averageAttainment'], 100.0)
        # No course of the programme was taught in Spring-2023: no GA has a result for that term.
        self.assertEqual(self.client_for(self.qa).get(url + '&term=Spring-2023').data['attributes'], [])

    def test_student_courses_include_ga_by_questions(self):
        from core.models import Student
        su = User.objects.create(username='s@x.com', email='s@x.com', role='student')
        Student.objects.create(user=su, reg_no='R1', program=self.program, department=self.dept)
        r = self.client_for(su).get('/api/student/courses/')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.data[0]['gaAttainments'],
                         [{'gaId': 'CS1', 'gaTitle': 'Knowledge', 'passed': 1, 'total': 1, 'percent': 100.0, 'attained': True}])

    # ── CLO CQI gets the semester from the plan ──────────────────────────────
    def test_clo_cqi_semester_comes_from_plan(self):
        from core.models import SemesterPlan
        SemesterPlan.objects.create(program=self.program, semester='3rd', course_codes=['CS12'])
        c = self.client_for(self.qa)
        url = '/api/reports/clo-cqi/?departmentId=CS&programId=cs'
        self.assertEqual(c.get(url).data['courses'][0]['semester'], '3rd')
        self.assertEqual(len(c.get(url + '&semester=3rd').data['courses']), 1)
        self.assertEqual(c.get(url + '&semester=1st').data['courses'], [])

    def test_instructor_cqi_covers_own_active_courses_only(self):
        c = self.client_for(self.ua)
        r = c.get('/api/instructor/clo-cqi/')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual([x['courseCode'] for x in r.data['courses']], ['CS12'])
        clo1 = [x for x in r.data['courses'][0]['clos'] if x['code'] == 'CLO-1'][0]
        self.assertEqual(clo1['passed'], 1)                       # R1 8/10 passes, R2 2/10 fails
        self.assertEqual(self.client_for(self.qa).get('/api/instructor/clo-cqi/').status_code, 403)
        self._mark_absent('R3', 'absent')
        self.assertEqual(self._submit().status_code, 200)         # submitted -> no longer active
        self.assertEqual(c.get('/api/instructor/clo-cqi/').data['courses'], [])

    # ── Reports hold up on realistic data ────────────────────────────────────
    def test_program_wide_views_survive_many_questions(self):
        # SQLite refused the marks -> question prefetch once it spanned this many questions.
        from core.models import OBEQuestion, OBEStudentMark
        qs = OBEQuestion.objects.bulk_create([
            OBEQuestion(course=self.ic, unit_item=self.unit, frontend_id=f'bulk{i}', category_name='Quiz',
                        unit_no=1, question_name=f'Q{i}', max_marks=10, mapped_clos=['CLO-1'])
            for i in range(1200)
        ])
        OBEStudentMark.objects.bulk_create([OBEStudentMark(student=self.r1, question=q, score=5) for q in qs])
        c = self.client_for(self.qa)
        for url in ['/api/instructor/courses/', '/api/reports/co-attainment-summary/?programId=cs',
                    '/api/reports/at-risk-students/?programId=cs', '/api/reports/course-attainment/?courseCode=CS12']:
            self.assertEqual(c.get(url).status_code, 200, url)

    def test_co_summary_and_at_risk_take_the_semester_from_the_plan(self):
        from core.models import SemesterPlan
        SemesterPlan.objects.create(program=self.program, semester='3rd', course_codes=['CS12'])
        c = self.client_for(self.qa)
        co = '/api/reports/co-attainment-summary/?programId=cs'
        self.assertEqual(len(c.get(co + '&semester=3rd').data['courses']), 1)
        self.assertEqual(c.get(co + '&semester=1st').data['courses'], [])
        risk = '/api/reports/at-risk-students/?programId=cs'
        self.r2.obe_marks.update(score=0)
        from core.models import CLO, OBEQuestion, OBEStudentMark
        CLO.objects.create(course=self.ic, code='CLO-2', mapped_ga=self.ga, order=2)
        q2 = OBEQuestion.objects.create(course=self.ic, unit_item=self.unit, frontend_id='q2', category_name='Quiz',
                                        unit_no=1, question_name='Q2', max_marks=10, mapped_clos=['CLO-2'])
        OBEStudentMark.objects.create(student=self.r2, question=q2, score=0)
        self.assertIn('R2', [s['regNo'] for s in c.get(risk + '&semester=3rd').data['students']])
        self.assertEqual(c.get(risk + '&semester=1st').data['students'], [])

    # ── Semester comes from the reg number and the date ──────────────────────
    def test_semester_from_reg_no(self):
        import datetime
        from core.models import semester_from_reg_no as sem
        fall_2026 = datetime.date(2026, 11, 1)
        self.assertEqual(sem('22144-SP23', fall_2026), '8th')
        self.assertEqual(sem('052-SP23-22144', fall_2026), '8th')
        self.assertEqual(sem('FA23-BSCS-001', fall_2026), '7th')
        self.assertEqual(sem('22144-sp26', fall_2026), '2nd')
        self.assertEqual(sem('22144-FA26', fall_2026), '1st')
        self.assertEqual(sem('22144-SP20', fall_2026), '8th')    # never past 8th
        self.assertEqual(sem('22144-SP27', fall_2026), '1st')    # admitted early
        self.assertEqual(sem('22144-FA26', datetime.date(2027, 1, 31)), '1st')   # January is still Fall
        self.assertEqual(sem('22144-FA26', datetime.date(2027, 2, 1)), '2nd')
        self.assertIsNone(sem('R1', fall_2026))

    def test_login_and_student_list_use_the_calculated_semester(self):
        import datetime
        from unittest import mock
        from core.models import AdmissionStudent, Student
        AdmissionStudent.objects.create(reg_no='22144-SP23', name='A', email='a1@x.com', department=self.dept,
                                        program=self.program, batch='Spring', semester='1st')
        AdmissionStudent.objects.create(reg_no='ROLL7', name='B', email='b1@x.com', department=self.dept,
                                        program=self.program, batch='Fall', semester='3rd')
        su = User.objects.create(username='a1@x.com', email='a1@x.com', role='student')
        su.set_password('secret-pass-1')
        su.save()
        Student.objects.create(user=su, reg_no='22144-SP23', program=self.program, department=self.dept)
        with mock.patch('core.models.timezone.localdate', return_value=datetime.date(2026, 11, 1)):
            rows = {s['regNo']: s['semester'] for s in self.client_for(self.qa).get('/api/students/').data}
            login = self.client_for(self.qa).post('/api/auth/login/', {'email': 'a1@x.com', 'password': 'secret-pass-1'}, format='json')
        self.assertEqual(rows, {'22144-SP23': '8th', 'ROLL7': '3rd'})     # no batch: the saved one
        self.assertEqual(login.data['user']['semester'], '8th')

    def test_batch_report_finds_batch_at_end_of_reg_no(self):
        from core.models import AdmissionStudent
        AdmissionStudent.objects.create(reg_no='22144-SP23', name='A', email='a2@x.com', department=self.dept,
                                        program=self.program, batch='Spring')
        AdmissionStudent.objects.create(reg_no='22145-FA23', name='B', email='b2@x.com', department=self.dept,
                                        program=self.program, batch='Fall')
        r = self.client_for(self.qa).get('/api/reports/batch-ga-attainment/?batch=sp23&departmentId=CS')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.data['studentCount'], 1)

    # ── Past course entry by the department ──────────────────────────────────
    def _past_setup(self):
        from core.models import AdmissionStudent
        for reg_no, batch in (('22101-SP23', 'Spring'), ('22102-SP23', 'Spring'), ('22103-FA26', 'Fall')):
            AdmissionStudent.objects.create(reg_no=reg_no, name=reg_no, email=f'{reg_no}@x.com', department=self.dept,
                                            program=self.program, batch=batch)
        return self.client_for(self.da)

    def _past_create(self, c, **over):
        body = {'programId': 'CS', 'courseCode': 'CS12', 'academicYear': 'Spring-2023', 'teacherId': 'EB',
                'students': [{'regNo': '22101-SP23', 'name': 'One'}, {'regNo': '22102-SP23', 'name': 'Two'}]}
        return c.post('/api/admin/past-courses/', {**body, **over}, format='json')

    def _past_marks(self, c, course_id, r1=9, r2=None):
        # Each save carries what the screen has, as the browser's autosave does.
        course = c.get(f'/api/admin/past-courses/{course_id}/').data
        marks = {'22101-SP23': {'q1': r1}, '22102-SP23': {'q1': r2 if r2 is not None else r1}}
        r = c.post('/api/admin/past-courses/save/', {'courses': [{
            'id': course_id, 'courseType': 'Theory', 'code': 'HACKED', 'academicYear': 'Fall-2010',
            'categories': [{'name': 'Quiz', 'percentage': 100, 'units': 1}],
            'unitsData': {'Quiz': [{'unitNo': 1, 'totalMarks': 10, 'weightage': 100, 'passing': 5}]},
            'obeQuestions': [{'id': 'q1', 'categoryName': 'Quiz', 'unitNo': 1, 'questionName': 'Q1',
                              'maxMarks': 10, 'mappedCLOs': ['CLO-1']}],
            'students': course['students'] + [{'regNo': 'INJECTED', 'name': 'X'}],
            'obeMarks': marks,
        }]}, format='json')
        self.assertEqual(r.status_code, 200, r.content)

    def test_past_course_goes_from_draft_to_teacher_reports_and_student(self):
        from core.models import FinalResult, InstructorCourse, Student
        c = self._past_setup()
        r = self._past_create(c)
        self.assertEqual(r.status_code, 201, r.content)
        cid = r.data['id']

        # Setup was copied from the earlier offering of this course.
        detail = c.get(f'/api/admin/past-courses/{cid}/').data
        self.assertEqual(detail['clos'][0]['code'], 'CLO-1')
        self.assertEqual(detail['academicYear'], 'Spring-2023')

        self._past_marks(c, cid)
        ic = InstructorCourse.objects.get(frontend_id=cid)
        self.assertEqual((ic.code, ic.academic_year, ic.students.count()), ('CS12', 'Spring-2023', 2))  # not HACKED/INJECTED

        # A draft: not on the teacher's list, not theirs to edit, not on the student's dashboard.
        teacher = self.client_for(self.ub)
        self.assertEqual(teacher.get('/api/instructor/courses/').data, [])
        self.assertEqual(teacher.get('/api/instructor/past-courses/').data, [])
        self.assertEqual(teacher.post('/api/instructor/courses/', {'courses': [{'id': cid, 'departmentId': 'CS'}]},
                                      format='json').status_code, 400)
        su = User.objects.create(username='s@x.com', email='s@x.com', role='student')
        Student.objects.create(user=su, reg_no='22101-SP23', program=self.program, department=self.dept)
        student = self.client_for(su)
        self.assertEqual(student.get('/api/student/courses/').data, [])

        r = c.post(f'/api/admin/past-courses/{cid}/submit/', {}, format='json')
        self.assertEqual(r.status_code, 200, r.content)

        result = FinalResult.objects.get(student_reg_no='22101-SP23', course_code='CS12', academic_year='Spring-2023')
        self.assertEqual(result.grade_letter, 'A')
        self.assertEqual(result.instructor_name, self.ub.get_full_name() or self.ub.email)

        past = teacher.get('/api/instructor/past-courses/').data
        self.assertEqual([p['id'] for p in past], [cid])
        self.assertEqual(past[0]['state'], 'finalized')
        self.assertEqual(teacher.get(f'/api/instructor/past-courses/{cid}/').status_code, 200)

        self.assertEqual([x['code'] for x in student.get('/api/student/courses/').data], ['CS12'])
        ga = self.client_for(self.qa).get('/api/reports/course-ga-students/?courseCode=CS12&programId=CS').data
        block = next(o for o in ga['offerings'] if o['id'] == cid)
        self.assertEqual(block['gas'][0]['studentsAttained'], 2)

        # A finalized course can't be changed until it is reopened, which clears its grades.
        self.assertEqual(c.post('/api/admin/past-courses/save/', {'courses': [{'id': cid}]}, format='json').status_code, 400)
        self.assertEqual(c.delete(f'/api/admin/past-courses/{cid}/').status_code, 400)
        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/reopen/', {}, format='json').status_code, 200)
        self.assertFalse(FinalResult.objects.filter(source_course__frontend_id=cid).exists())
        self.assertEqual(teacher.get('/api/instructor/past-courses/').data, [])
        self._past_marks(c, cid, r1=3)
        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/submit/', {}, format='json').status_code, 200)
        result = FinalResult.objects.get(student_reg_no='22101-SP23', course_code='CS12', academic_year='Spring-2023')
        self.assertEqual(result.grade_letter, 'F')

    def test_student_ga_transcript_is_own_and_finalized_only(self):
        from core.models import FinalResult, Student
        c = self._past_setup()
        cid = self._past_create(c).data['id']
        self._past_marks(c, cid)

        su = User.objects.create(username='s@x.com', email='s@x.com', role='student')
        Student.objects.create(user=su, reg_no='22101-SP23', program=self.program, department=self.dept)
        student = self.client_for(su)
        url = '/api/reports/student-ga-questions/'

        # While the course is open it is not on the transcript.
        self.assertEqual(student.get(url).data['courses'], [])

        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/submit/', {}, format='json').status_code, 200)
        data = student.get(url + '?regNo=22102-SP23').data   # asking for someone else returns their own
        self.assertEqual(data['regNo'], '22101-SP23')
        self.assertEqual([x['courseCode'] for x in data['courses']], ['CS12'])
        self.assertEqual(data['courses'][0]['grade'], 'A')
        self.assertTrue(data['gas'][0]['attained'])

        # Each course carries the question marks behind its GA status, consistent with the counts.
        for course_ga in data['courses'][0]['gas'].values():
            qs = course_ga['questions']
            self.assertEqual(len(qs), course_ga['total'])
            self.assertEqual(sum(1 for q in qs if q['passed']), course_ga['passed'])
            for q in qs:
                self.assertEqual(set(q), {'assessment', 'question', 'clo', 'obtained', 'maxMarks', 'percent', 'passed'})
                self.assertLessEqual(q['obtained'], q['maxMarks'])

        # The grade is the permanent one, even if the live calculation would differ.
        FinalResult.objects.filter(student_reg_no='22101-SP23', course_code='CS12').update(grade_letter='B+')
        self.assertEqual(student.get(url).data['courses'][0]['grade'], 'B+')

        self.assertEqual(self.client_for(self.ub).get(url + '?regNo=22101-SP23').status_code, 403)
        self.assertEqual(self.client_for(self.qa).get(url + '?regNo=22102-SP23').data['regNo'], '22102-SP23')

    def test_past_course_refuses_bad_terms_and_students(self):
        c = self._past_setup()
        for term in ('Fall-2026', 'Spring-2099', 'Autumn'):
            self.assertEqual(self._past_create(c, academicYear=term).status_code, 400, term)
        self.assertEqual(self._past_create(c, students=[]).status_code, 400)
        self.assertEqual(self._past_create(c, courseCode='NOPE').status_code, 400)
        self.assertEqual(self._past_create(c, students=[{'regNo': 'GHOST'}]).status_code, 400)
        # Admitted after the term.
        self.assertEqual(self._past_create(c, students=[{'regNo': '22103-FA26'}]).status_code, 400)

        cid = self._past_create(c).data['id']
        self.assertEqual(self._past_create(c).status_code, 400)                                 # same teacher again
        # Another teacher, same course and term: one student can't have it twice.
        r = self._past_create(c, teacherId='EA', students=[{'regNo': '22101-SP23'}])
        self.assertEqual(r.status_code, 400, r.content)
        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/students/', {'students': [{'regNo': 'GHOST'}]},
                                format='json').status_code, 400)

    def test_past_course_finalize_needs_ga_mapping_and_all_marks(self):
        from core.models import CLO, InstructorCourse
        c = self._past_setup()
        cid = self._past_create(c).data['id']
        check = c.get(f'/api/admin/past-courses/{cid}/submit/').data
        self.assertTrue(check['warnings'])                                        # nobody has a mark yet
        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/submit/', {}, format='json').status_code, 409)
        self._past_marks(c, cid)
        one = self.CourseStudent.objects.get(course__frontend_id=cid, reg_no='22102-SP23')
        marks = list(one.obe_marks.all())
        one.obe_marks.all().delete()
        self.assertEqual(c.get(f'/api/admin/past-courses/{cid}/submit/').data['missing'][0]['regNo'], '22102-SP23')
        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/submit/', {}, format='json').status_code, 400)
        for m in marks:
            m.pk = None
            m.save()
        CLO.objects.filter(course__frontend_id=cid).update(mapped_ga=None)
        r = c.get(f'/api/admin/past-courses/{cid}/submit/')
        self.assertIn('CLO-1 is not mapped to a GA.', r.data['errors'])
        self.assertEqual(c.post(f'/api/admin/past-courses/{cid}/submit/', {}, format='json').status_code, 400)
        self.assertEqual(InstructorCourse.objects.get(frontend_id=cid).status, 'active')

    def test_past_course_belongs_to_its_department(self):
        from core.models import DeptAdminProfile
        c = self._past_setup()
        cid = self._past_create(c).data['id']
        other = Department.objects.create(dept_id='EE', name='Electrical')
        u = User.objects.create(username='ee@x.com', email='ee@x.com', role='dept_admin')
        DeptAdminProfile.objects.create(user=u, employee_id='DA2', department=other)
        c2 = self.client_for(u)
        self.assertEqual(c2.get('/api/admin/past-courses/').data, [])
        self.assertEqual(c2.get(f'/api/admin/past-courses/{cid}/').status_code, 404)
        self.assertEqual(c2.delete(f'/api/admin/past-courses/{cid}/').status_code, 404)
        self.assertEqual(self.client_for(self.ua).get('/api/admin/past-courses/').status_code, 403)
        self.assertEqual(self.client_for(self.qa).get('/api/admin/past-courses/').status_code, 403)

    def test_past_course_does_not_stop_a_new_term_gradebook(self):
        from core.models import CourseAssignment, InstructorCourse
        c = self._past_setup()
        self._past_create(c)
        CourseAssignment.objects.create(instructor=self.ub.instructor_profile, course=self.course,
                                        program=self.program, academic_year='Fall-2026')
        data = self.client_for(self.ub).get('/api/instructor/courses/').data
        self.assertEqual([x['academicYear'] for x in data], ['Fall-2026'])

    def test_eligible_students_suggest_the_batch_on_plan(self):
        from core.models import SemesterPlan
        c = self._past_setup()
        SemesterPlan.objects.create(program=self.program, semester='1st', course_codes=['CS12'])
        r = c.get('/api/admin/past-courses/eligible-students/?programId=CS&courseCode=CS12&academicYear=Spring-2023')
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.data['semester'], '1st')
        self.assertEqual([(s['regNo'], s['semesterInTerm'], s['suggested']) for s in r.data['students']],
                         [('22101-SP23', '1st', True), ('22102-SP23', '1st', True)])    # FA26 not admitted yet
        r = c.get('/api/admin/past-courses/eligible-students/?programId=CS&courseCode=CS12&academicYear=Fall-2023')
        self.assertEqual([(s['semesterInTerm'], s['suggested']) for s in r.data['students']],
                         [('2nd', False), ('2nd', False)])                               # a retake, if taken

    # ── Smaller audit fixes ──────────────────────────────────────────────────
    def test_other_instructor_cannot_touch_clos(self):
        b = self.client_for(self.ub)
        self.assertEqual(b.get('/api/instructor/courses/ic-a/clos/').status_code, 404)
        self.assertEqual(self.client_for(self.ua).get('/api/instructor/courses/ic-a/clos/').status_code, 200)

    def test_unassign_removes_only_that_term(self):
        CourseAssignment.objects.create(instructor=self.pa, course=self.course, program=self.program, academic_year='Fall-2025')
        CourseAssignment.objects.create(instructor=self.pa, course=self.course, program=self.program, academic_year='Spring-2026')
        r = self.client_for(self.da).delete('/api/admin/course-assignments/', {
            'teacherId': 'EA', 'courseCode': 'CS12', 'programId': 'cs', 'academicYear': 'Fall-2025'}, format='json')
        self.assertEqual(r.status_code, 204, r.content)
        self.assertEqual(list(CourseAssignment.objects.values_list('academic_year', flat=True)), ['Spring-2026'])

    def test_custom_grade_percentage_comes_back_as_range(self):
        from core.models import GradeScale
        for i, (g, m) in enumerate([('A', 88), ('B+', 81), ('F', 0)]):
            GradeScale.objects.create(course=self.ic, grade=g, min_percentage=m, points=4 - i, order=i)
        data = self.client_for(self.ua).get('/api/instructor/courses/').data
        tiers = {t['grade']: t['percentage'] for t in data[0]['customGradingSystem']}
        self.assertEqual(tiers, {'A': '88% - 100%', 'B+': '81% - 87%', 'F': 'Below 81%'})

    def test_marks_in_omitted_category_survive_save(self):
        from core.models import StudentMark
        project = MarksCategory.objects.create(course=self.course, name='Project', percentage=20, units=1, order=1)
        punit = UnitItem.objects.create(category=project, unit_no=1, total_marks=10, weightage=100, passing=5)
        StudentMark.objects.create(student=self.r1, unit_item=punit, score=6)
        self.assertEqual(self._save(None, 9).status_code, 200)
        self.assertTrue(StudentMark.objects.filter(student=self.r1, unit_item=punit, score=6).exists())
