from django.core.management.base import BaseCommand
from accounts.models import Citizen


MOCK_CITIZENS = [
    {
        "citizenship_number": "12-34-56-78901",
        "full_name": "samikshya subedi",
        "date_of_birth": "2000-01-01",
        "address": "Kathmandu, Kathmandu Metropolitan City, Ward 32",
    },
    {
        "citizenship_number": "11-22-33-44444",
        "full_name": "Jane Smith",
        "date_of_birth": "2000-05-15",
        "address": "Bhaktapur, Bhaktapur Municipality, Ward 10",
    },
    {
        "citizenship_number": "99-88-77-66666",
        "full_name": "Admin User",
        "date_of_birth": "2010-10-10",
        "address": "Lalitpur, Lalitpur Metropolitan City, Ward 29",
    },
]


class Command(BaseCommand):
    help = "Seed mock citizens from server.ts into the database"

    def handle(self, *args, **kwargs):
        created = 0
        for c in MOCK_CITIZENS:
            _, was_created = Citizen.objects.get_or_create(
                citizenship_number=c["citizenship_number"],
                defaults={
                    "full_name":    c["full_name"],
                    "date_of_birth": c["date_of_birth"],
                    "address":      c["address"],
                },
            )
            if was_created:
                created += 1

        self.stdout.write(
            self.style.SUCCESS(f"✅ Seeded {created} new citizen(s). "
            f"{len(MOCK_CITIZENS) - created} already existed.")
        )