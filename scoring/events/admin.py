from django.contrib import admin

from .models import Event
from .models import Participant
from .models import Score


@admin.register(Score)
class ScoreAdmin(admin.ModelAdmin):
    list_display = [
        "event",
        "participant",
        "total_score",
        "air_score",
        "turns_score",
        "time_score",
    ]


admin.site.register(Event)
admin.site.register(Participant)
