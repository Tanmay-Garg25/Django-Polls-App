from django.urls import path

from . import views

app_name = "polls"

urlpatterns = [
    # path("", views.index, name="index"),
    path("", views.IndexView.as_view(), name="index"),
    # path("<int:question_id>/", views.detail, name="detail"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    # path("<int:question_id>/results/", views.result, name="results"),
    # as_view() is for maintaing the request response
    path("<int:pk>/results/", views.ResultView.as_view(), name="results"),
    path("<int:question_id>/votes/", views.votes, name="votes"),
    
]