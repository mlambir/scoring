import random

import factory
from django.urls import reverse
from factory.django import DjangoModelFactory

from scoring.events.models import Participant


class EventFactory(DjangoModelFactory):
    class Meta:
        model = "events.Event"

    date = factory.Faker("date")
    name = factory.Faker("sentence")


class ParticipantFactory(DjangoModelFactory):
    class Meta:
        model = "events.Participant"

    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    nation = factory.LazyFunction(lambda: random.choice(Participant.Nation.values))  # noqa: S311


class ScoreFactory(DjangoModelFactory):
    class Meta:
        model = "events.Score"

    event = factory.SubFactory(EventFactory)
    participant = factory.SubFactory(ParticipantFactory)
    turns_score = factory.Faker("pyfloat", min_value=0, max_value=10)
    air_score = factory.Faker("pyfloat", min_value=0, max_value=10)
    time_score = factory.Faker("pyfloat", min_value=0, max_value=10)


def test_event_list_no_ties(db, client):
    event = EventFactory()
    score1 = ScoreFactory(event=event, turns_score=1, air_score=2, time_score=3)
    score2 = ScoreFactory(event=event, turns_score=4, air_score=5, time_score=6)

    response = client.get(reverse("events:event_detail", args=[event.pk]))
    assert response.status_code == 200  # noqa: PLR2004
    assert "scores" in response.context
    assert len(response.context["scores"]) == 2  # noqa: PLR2004
    assert response.context["scores"][0].participant.pk == score2.participant.pk
    assert response.context["scores"][1].participant.pk == score1.participant.pk


def test_event_list_tied_air_score_wins(db, client):
    event = EventFactory()
    score1 = ScoreFactory(event=event, turns_score=1, air_score=2, time_score=3)
    score2 = ScoreFactory(event=event, turns_score=2, air_score=1, time_score=3)

    response = client.get(reverse("events:event_detail", args=[event.pk]))
    assert response.status_code == 200  # noqa: PLR2004
    assert "scores" in response.context
    assert len(response.context["scores"]) == 2  # noqa: PLR2004
    assert (
        response.context["scores"][0].total_score
        == response.context["scores"][1].total_score
    )
    assert response.context["scores"][0].participant.pk == score1.participant.pk
    assert response.context["scores"][1].participant.pk == score2.participant.pk


def test_event_list_tied_turns_score_wins(db, client):
    event = EventFactory()
    score1 = ScoreFactory(event=event, turns_score=1, air_score=1, time_score=4)
    score2 = ScoreFactory(event=event, turns_score=2, air_score=1, time_score=3)

    response = client.get(reverse("events:event_detail", args=[event.pk]))
    assert response.status_code == 200  # noqa: PLR2004
    assert "scores" in response.context
    assert len(response.context["scores"]) == 2  # noqa: PLR2004
    assert (
        response.context["scores"][0].total_score
        == response.context["scores"][1].total_score
    )
    assert response.context["scores"][0].participant.pk == score2.participant.pk
    assert response.context["scores"][1].participant.pk == score1.participant.pk


def test_event_list_tied_alphabetical(db, client):
    event = EventFactory()
    ScoreFactory(event=event, turns_score=1, air_score=1, time_score=1)
    ScoreFactory(event=event, turns_score=1, air_score=1, time_score=1)

    response = client.get(reverse("events:event_detail", args=[event.pk]))
    assert response.status_code == 200  # noqa: PLR2004
    assert "scores" in response.context
    assert len(response.context["scores"]) == 2  # noqa: PLR2004
    assert (
        response.context["scores"][0].total_score
        == response.context["scores"][1].total_score
    )
    assert response.context["scores"][0].position == 1
    assert response.context["scores"][1].position == 1
    assert (
        response.context["scores"][0].participant.last_name
        < response.context["scores"][1].participant.last_name
    )
