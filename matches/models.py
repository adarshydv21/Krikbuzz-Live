from django.db import models

class Match(models.Model):
    team1 = models.CharField(max_length=100)
    team2 = models.CharField(max_length=100)
    match_type = models.CharField(max_length=100)
    score1 = models.CharField(max_length=50, default="Yet to bat")
    score2 = models.CharField(max_length=50, default="Yet to bat")
    overs = models.CharField(max_length=50, default="0 Overs")
    status = models.CharField(max_length=30, default="UPCOMING")

    def __str__(self):
        return f"{self.team1} vs {self.team2}"