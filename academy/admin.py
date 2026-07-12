from django.contrib import admin
from .models import Contact, TrialBooking


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "country")
    search_fields = ("name", "email", "country")
    list_filter = ("country",)


admin.site.register(TrialBooking)
