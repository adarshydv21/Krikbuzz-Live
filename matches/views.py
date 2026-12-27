
from django.shortcuts import render, get_object_or_404
from .models import Match

def home(request):
    live_matches = Match.objects.all()

    return render(request, "matches/home.html", {
        "live_matches": live_matches
    })

# Match Details
def match_detail(request, match_id):
    match = get_object_or_404(Match, id=match_id)

    commentary = [
        "18.2 - Demo: Single taken by the batter.",
        "18.1 - Demo: Good length delivery, no run."
    ]

    return render(request, "matches/match_detail.html", {
        "match": match,
        "commentary": commentary
    })