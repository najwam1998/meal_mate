from django.db import models


class Meal(models.Model):
    name = models.CharField(max_length=100, unique=True)
    ingredients = models.JSONField()
    calories = models.FloatField()
    recipe = models.TextField()

    def __str__(self):
        return self.name


class MealPlan(models.Model):
    date = models.DateField()
    meals = models.ManyToManyField(Meal)
    total_calories = models.FloatField(default=0)

