from django.urls import path

from scoring.events.views import EventDetailView
from scoring.events.views import EventListView

app_name = "events"
urlpatterns = [
    path("", view=EventListView.as_view(), name="event_list"),
    path("<int:pk>/", view=EventDetailView.as_view(), name="event_detail"),
]
