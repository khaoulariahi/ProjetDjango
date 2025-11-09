from django.urls import path
from .views import *
#from . import views
urlpatterns = [
    #path("liste/", views.all_conferences, name="conference_liste"),
    path("liste/", ConferenceList.as_view(), name="conference_liste"),
    path("details/<int:pk>", ConferenceDetails.as_view(), name="conference_details"),
    path("form/", ConferenceCreate.as_view(), name="conference_add"),
    path("<int:pk>/edit/", ConferenceUpdate.as_view(), name="conference_edit"),
    path("<int:pk>/delete/", ConferenceDelete.as_view(), name="conference_delete"),
    path("<int:conference_id>/submissions/", SubmissionList.as_view(), name="submission_liste"),
    path('<int:conference_id>/submissions/form/', SubmissionCreate.as_view(), name='submission_add'),
    path('<int:conference_id>/submissions/<str:pk>/', SubmissionDetails.as_view(), name='submission_details'),
   path('<int:conference_id>/submissions/<str:pk>/edit/', SubmissionUpdate.as_view(), name='submission_edit'),
]
    