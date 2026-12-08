from django.contrib import admin
from .models import Trip, TripPoint, TripSegment


class TripPointInline(admin.TabularInline):
    model = TripPoint
    extra = 1
    ordering = ('order',)


class TripSegmentInline(admin.TabularInline):
    model = TripSegment
    fk_name = 'trip'
    extra = 1
    autocomplete_fields = ['start_point', 'end_point']


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'owner',
        'start_date',
        'end_date',
        'created_at',
    )
    list_filter = ('start_date', 'created_at')
    search_fields = ('title', 'owner__username')
    date_hierarchy = 'start_date'
    autocomplete_fields = ['owner']
    inlines = [TripPointInline, TripSegmentInline]


@admin.register(TripPoint)
class TripPointAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'trip',
        'order',
        'latitude',
        'longitude',
        'country_code',
    )
    list_filter = ('country_code',)
    search_fields = ('name', 'trip__title')
    ordering = ('trip', 'order')
    autocomplete_fields = ['trip']


@admin.register(TripSegment)
class TripSegmentAdmin(admin.ModelAdmin):
    list_display = (
        'trip',
        'start_point',
        'end_point',
        'transport_mode',
        'distance_km',
    )
    list_filter = ('transport_mode',)
    search_fields = (
        'trip__title',
        'start_point__name',
        'end_point__name',
    )
    autocomplete_fields = ['trip', 'start_point', 'end_point']
