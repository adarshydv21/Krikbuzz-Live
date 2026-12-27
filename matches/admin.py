
from django.contrib import admin
from .models import Match

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = (
        'team1',
        'team2',
        'score1',
        'score2',
        'overs',
        'status',
        'match_type'
    )

    list_filter = ('status', 'match_type')

    search_fields = ('team1', 'team2')

    ordering = ('-id',)