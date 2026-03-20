from django.urls import path
from .views import (
    CourseListCreateView, CourseDetailView,
    AssignmentListCreateView, AssignmentDetailView,
    SubmissionCreateView, EnrollInCourseView,
    EnrolledCoursesListView, InstructorSubmissionsView
)

urlpatterns = [
    path('', CourseListCreateView.as_view(), name='course-list'),
    path('<int:pk>/', CourseDetailView.as_view(), name='course-delete'),
    path('assignments/', AssignmentListCreateView.as_view(), name='assignment-list'),
    path('assignments/<int:pk>/', AssignmentDetailView.as_view(), name='assignment-delete'),
    path('enroll/', EnrollInCourseView.as_view(), name='enroll'),
    path('enrolled/', EnrolledCoursesListView.as_view(), name='enrolled-list'),
    path('submissions/', SubmissionCreateView.as_view(), name='submission-create'),
    path('instructor-submissions/', InstructorSubmissionsView.as_view(), name='instructor-submissions'),
]