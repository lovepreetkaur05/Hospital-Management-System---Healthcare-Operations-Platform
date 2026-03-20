from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from .models import Course, Assignment, Submission, Enrollment
from .serializers import CourseSerializer, AssignmentSerializer, SubmissionSerializer, EnrollmentSerializer

class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    
    def perform_create(self, serializer):
        if self.request.user.role == 'instructor' or self.request.user.is_staff:
            serializer.save(instructor=self.request.user)
        else:
            raise PermissionDenied("Only instructors can create courses.")

class CourseDetailView(generics.RetrieveDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_destroy(self, instance):
        if instance.instructor == self.request.user or self.request.user.is_staff:
            instance.delete()
        else:
            raise PermissionDenied("You do not have permission to delete this course.")

class AssignmentListCreateView(generics.ListCreateAPIView):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        course = serializer.validated_data['course']
        if course.instructor == self.request.user or self.request.user.is_staff:
            serializer.save()
        else:
            raise PermissionDenied("You can only add assignments to your own courses.")

class AssignmentDetailView(generics.DestroyAPIView):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_destroy(self, instance):
        if instance.course.instructor == self.request.user or self.request.user.is_staff:
            instance.delete()
        else:
            raise PermissionDenied("You cannot delete this assignment.")

class InstructorSubmissionsView(generics.ListAPIView):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Submission.objects.filter(assignment__course__instructor=self.request.user)

class EnrollInCourseView(generics.CreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        course_id = request.data.get('course')
        course = Course.objects.get(id=course_id)
        Enrollment.objects.get_or_create(student=request.user, course=course)
        return Response({"message": "Enrolled"}, status=status.HTTP_201_CREATED)

class EnrolledCoursesListView(generics.ListAPIView):
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Course.objects.filter(enrolled_students__student=self.request.user)

class SubmissionCreateView(generics.CreateAPIView):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(student=self.request.user)