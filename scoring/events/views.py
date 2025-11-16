from typing import Any

from django.views.generic import DetailView
from django.views.generic import ListView

from .models import Event

# Create your views here.


class EventListView(ListView):
    model = Event


class EventDetailView(DetailView):
    model = Event

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["scores"] = sorted(
            self.object.scores.all(),
            key=lambda s: (-s.total_score, -s.air_score, -s.turns_score, -s.time_score),
        )
        position = 0
        prev = []
        for score in context["scores"]:
            curr = (
                score.total_score,
                score.air_score,
                score.turns_score,
                score.time_score,
            )
            if curr != prev:
                position += 1
            score.position = position
            prev = curr

        return context
