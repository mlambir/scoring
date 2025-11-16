from django.core.management.base import BaseCommand
from factory.faker import faker

from scoring.events.models import Event
from scoring.events.models import Participant
from scoring.events.models import Score


class Command(BaseCommand):
    help = "Creates random events for testing"

    def handle(self, *args, **options):
        fake = faker.Faker()
        participants = [
            Participant.objects.create(
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                nation=fake.random_element(Participant.Nation.values),
            )
            for _ in range(50)
        ]

        for _i in range(5):
            event = Event.objects.create(
                name=fake.sentence(),
                date=fake.date_this_month(),
            )

            for p in participants:
                Score.objects.create(
                    event=event,
                    participant=p,
                    turns_score=fake.pyfloat(min_value=0, max_value=10),
                    air_score=fake.pyfloat(min_value=0, max_value=10),
                    time_score=fake.pyfloat(min_value=0, max_value=10),
                )
