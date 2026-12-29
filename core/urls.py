from django.urls import path
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework_simplejwt.views import TokenRefreshView


@csrf_exempt
def health_check(request):
    """
    GET /api/health/
    Lightweight, unauthenticated liveness probe for frontend connectivity checks.
    Deliberately does not touch the database — this needs to answer even if the
    DB is having problems, so the frontend can distinguish "server is down" from
    "server is up but degraded".
    """
    return JsonResponse({'status': 'ok'})

from .views import (
    LoginView,
    DepartmentListView, DepartmentDetailView,
    ProgramListView, ProgramDetailView,
    GraduateAttributeListView,
    CourseListView, CourseDetailView,
    InstructorProfileView,
    InstructorCourseView,
    TeacherListView,
    TeacherOnboardingView,
    ChangePasswordView,
    CourseAssignmentView,
    StudentEnrollmentView,
    FinalizeCourseView,
    FinalResultsView,
    SemesterPlanView,
    StudentCoursesView,
    AdmissionStudentListView, AdmissionStudentDetailView,
    CLOListView, CLODetailView,
    InstructorCourseStudentView,
    InstructorCourseSubmitView, InstructorStudentStatusView, InstructorPastCoursesView, InstructorPastCourseDetailView,
    ReturnCourseView,
    CourseResultsPreviewView, ClosedCourseListView, ClosedCourseDetailView,
    PastCourseListView, PastCourseEligibleStudentsView, PastCourseSaveView, PastCourseDetailView,
    PastCourseStudentsView, PastCourseStudentStatusView, PastCourseFinalizeView, PastCourseReopenView,
    DeptAdminProfileView,
    # Reports
    ProgramGAAttainmentView,
    ProgramGAAttainmentBySemesterView,
    BatchGAAttainmentView,
    StudentGAAttainmentView,
    CourseAttainmentView,
    CourseGAStudentAttainmentView,
    StudentGAQuestionAttainmentView,
    StudentSummaryView,
    COAttainmentSummaryView,
    POAttainmentView,
    AtRiskStudentsView,
    CLOCQIReportView, InstructorCQIReportView,
    CohortLevelGAView,
    StudentCLOAttainmentView,
    IndirectGAView,
    CohortLevelPOView,
)
from .survey_views import (
    SurveyAlumniReportView, SurveyAnalysisView, SurveyFormsView, SurveyMappingView, SurveyQuestionView,
    SurveyResultsView, SurveyUploadDetailView, SurveyUploadView,
)

urlpatterns = [
    path('health/', health_check, name='health_check'),

    path('auth/login/',         LoginView.as_view(),        name='login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('departments/',            DepartmentListView.as_view(),   name='department_list'),
    path('departments/<str:slug>/', DepartmentDetailView.as_view(), name='department_detail'),

    path('programs/',            ProgramListView.as_view(),   name='program_list'),
    path('programs/<str:slug>/', ProgramDetailView.as_view(), name='program_detail'),

    path('gas/', GraduateAttributeListView.as_view(), name='ga_list'),

    path('courses/',            CourseListView.as_view(),   name='course_list'),
    path('courses/<str:slug>/', CourseDetailView.as_view(), name='course_detail'),

    path('instructor/profile/', InstructorProfileView.as_view(), name='instructor_profile'),
    path('instructor/courses/', InstructorCourseView.as_view(),  name='instructor_courses'),
    path('instructor/clo-cqi/', InstructorCQIReportView.as_view(), name='instructor_clo_cqi'),
    path('instructor/past-courses/', InstructorPastCoursesView.as_view(), name='instructor_past_courses'),
    path('instructor/past-courses/<str:frontend_id>/', InstructorPastCourseDetailView.as_view(), name='instructor_past_course_detail'),
    path('instructor/courses/<str:frontend_id>/', InstructorCourseView.as_view(), name='instructor_course_detail'),

    # CLO management per instructor course
    path('instructor/courses/<str:frontend_id>/clos/',           CLOListView.as_view(),   name='clo_list'),
    path('instructor/courses/<str:frontend_id>/clos/<int:clo_id>/', CLODetailView.as_view(), name='clo_detail'),
    path('instructor/courses/<str:frontend_id>/students/',         InstructorCourseStudentView.as_view(), name='instructor_course_students'),
    path('instructor/courses/<str:frontend_id>/submit/',           InstructorCourseSubmitView.as_view(),  name='instructor_course_submit'),
    path('instructor/courses/<str:frontend_id>/student-status/',   InstructorStudentStatusView.as_view(), name='instructor_student_status'),

    path('teachers/',                          TeacherListView.as_view(),          name='teacher_list'),
    path('admin/teachers/',                    TeacherOnboardingView.as_view(),    name='teacher_onboard'),
    path('admin/teachers/<str:employee_id>/',  TeacherOnboardingView.as_view(),    name='teacher_delete'),
    path('auth/change-password/',              ChangePasswordView.as_view(),       name='change_password'),
    path('admin/course-assignments/', CourseAssignmentView.as_view(), name='course_assignments'),
    path('admin/enroll/',             StudentEnrollmentView.as_view(), name='student_enrollment'),
    path('admin/finalize-course/',    FinalizeCourseView.as_view(),    name='finalize_course'),
    path('admin/return-course/',      ReturnCourseView.as_view(),      name='return_course'),
    path('admin/course-results/',     CourseResultsPreviewView.as_view(), name='course_results_preview'),
    path('admin/closed-courses/',                   ClosedCourseListView.as_view(),   name='closed_courses'),
    path('admin/closed-courses/<str:frontend_id>/', ClosedCourseDetailView.as_view(), name='closed_course_detail'),
    path('admin/past-courses/',                    PastCourseListView.as_view(),             name='past_courses'),
    path('admin/past-courses/eligible-students/',  PastCourseEligibleStudentsView.as_view(), name='past_course_eligible_students'),
    path('admin/past-courses/save/',               PastCourseSaveView.as_view(),             name='past_course_save'),
    path('admin/past-courses/<str:frontend_id>/',                PastCourseDetailView.as_view(),        name='past_course_detail'),
    path('admin/past-courses/<str:frontend_id>/students/',       PastCourseStudentsView.as_view(),      name='past_course_students'),
    path('admin/past-courses/<str:frontend_id>/student-status/', PastCourseStudentStatusView.as_view(), name='past_course_student_status'),
    path('admin/past-courses/<str:frontend_id>/submit/',         PastCourseFinalizeView.as_view(),      name='past_course_finalize'),
    path('admin/past-courses/<str:frontend_id>/reopen/',         PastCourseReopenView.as_view(),        name='past_course_reopen'),
    path('reports/final-results/',    FinalResultsView.as_view(),      name='final_results'),
    path('admin/semester-plans/',     SemesterPlanView.as_view(),     name='semester_plans'),

    path('student/courses/', StudentCoursesView.as_view(), name='student_courses'),

    path('students/',              AdmissionStudentListView.as_view(),   name='student_list'),
    path('students/<str:reg_no>/', AdmissionStudentDetailView.as_view(), name='student_detail'),

    path('admin/profile/', DeptAdminProfileView.as_view(), name='dept_admin_profile'),

    # Reports
    path('reports/program-ga-attainment/', ProgramGAAttainmentView.as_view(),  name='report_program_ga'),
    path('reports/program-ga-attainment-by-semester/', ProgramGAAttainmentBySemesterView.as_view(), name='report_program_ga_by_semester'),
    path('reports/batch-ga-attainment/',   BatchGAAttainmentView.as_view(),    name='report_batch_ga'),
    path('reports/student-ga-attainment/', StudentGAAttainmentView.as_view(),  name='report_student_ga'),
    path('reports/course-attainment/',     CourseAttainmentView.as_view(),     name='report_course'),
    path('reports/course-ga-students/',    CourseGAStudentAttainmentView.as_view(), name='report_course_ga_students'),
    path('reports/student-ga-questions/',  StudentGAQuestionAttainmentView.as_view(), name='report_student_ga_questions'),
    path('reports/student-summary/',       StudentSummaryView.as_view(),       name='report_student_summary'),
    # These 6 report views were fully implemented in views.py but never routed
    # here — every request to them from the frontend was silently 404ing.
    path('reports/co-attainment-summary/', COAttainmentSummaryView.as_view(),  name='report_co_summary'),
    path('reports/po-attainment/',         POAttainmentView.as_view(),         name='report_po_attainment'),
    path('reports/at-risk-students/',      AtRiskStudentsView.as_view(),       name='report_at_risk_students'),
    path('reports/clo-cqi/',               CLOCQIReportView.as_view(),         name='report_clo_cqi'),
    path('reports/clo-students/',          StudentCLOAttainmentView.as_view(), name='report_clo_students'),
    path('reports/cohort-ga/',             CohortLevelGAView.as_view(),        name='report_cohort_ga'),
    path('reports/indirect-ga/',           IndirectGAView.as_view(),           name='report_indirect_ga'),
    path('reports/cohort-po/',             CohortLevelPOView.as_view(),        name='report_cohort_po'),

    # Surveys (indirect assessment)
    path('surveys/forms/',                 SurveyFormsView.as_view(),          name='survey_forms'),
    path('surveys/mapping/',               SurveyMappingView.as_view(),        name='survey_mapping'),
    path('surveys/questions/',             SurveyQuestionView.as_view(),       name='survey_questions'),
    path('surveys/results/',               SurveyResultsView.as_view(),        name='survey_results'),
    path('surveys/alumni-report/',         SurveyAlumniReportView.as_view(),   name='survey_alumni_report'),
    path('surveys/analysis/',              SurveyAnalysisView.as_view(),       name='survey_analysis'),
    path('surveys/uploads/',               SurveyUploadView.as_view(),         name='survey_uploads'),
    path('surveys/uploads/<int:upload_id>/', SurveyUploadDetailView.as_view(), name='survey_upload_detail'),
]


