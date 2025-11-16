from django.db import models
from django.utils.translation import gettext_lazy as _


class Event(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()

    class Meta:
        ordering = [
            "-date",
            "name",
        ]

    def __str__(self) -> str:
        return f"{self.name} - {self.date}"


class Participant(models.Model):
    class Nation(models.TextChoices):
        NONE = "--", "N/A"
        US = "US", _("United States")
        AR = "AR", _("Argentina")
        MX = "MX", _("Mexico")

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    nation = models.CharField(
        max_length=2,
        choices=Nation.choices,
        null=False,
        default=Nation.NONE,
    )

    def __str__(self) -> str:
        return f"{self.last_name}, {self.first_name}"


class Score(models.Model):
    participant = models.ForeignKey(
        to=Participant,
        on_delete=models.CASCADE,
        related_name="scores",
    )
    event = models.ForeignKey(to=Event, on_delete=models.CASCADE, related_name="scores")
    turns_score = models.FloatField()
    air_score = models.FloatField()
    time_score = models.FloatField()

    class Meta:
        unique_together = ("participant", "event")
        ordering = [
            "-air_score",
            "-turns_score",
            "time_score",
            "participant__last_name",
        ]

    def __str__(self) -> str:
        return f"{self.event.name} - {self.participant}: {self.total_score}"

    @property
    def total_score(self):
        return self.time_score + self.air_score + self.turns_score
