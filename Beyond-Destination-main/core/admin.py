from django.contrib import admin
from .models import (
    Activity, Booking, Category, Destination, Hotel, Itinerary,
    Package, Profile, Review, TravelGuide, GuideMessage, BuddyMessage, MediaFile
)

for m in (Category, Destination, Hotel, Activity, Package, Profile, Booking, Itinerary, Review, TravelGuide, GuideMessage, BuddyMessage):
    admin.site.register(m)
