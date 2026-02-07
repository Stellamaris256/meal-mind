from django.db import models
from recipes.models import Recipe

DAYS = [
    ("Mon", "Monday"),
    ("Tue", "Tuesday"),
    ("Wed", "Wednesday"),
    ("Thu", "Thursday"),
    ("Fri", "Friday"),
    ("Sat", "Saturday"),
    ("Sun", "Sunday"),
]

MEALS = [
    ("Breakfast", "Breakfast"),
    ("Lunch", "Lunch"),
    ("Dinner", "Dinner"),
]

class MealPlan(models.Model):
    weekk_of = models.DateField()

    def __str__(self):
        return f"Meal Plan {self.weekk_of}"
    
class MealItem(models.Model):
    plan = models.ForeignKey(MealPlan,on_delete=models.CASCADE)
    day = models.CharField(max_length=10,choices=DAYS)
    meal_type = models.CharField(max_length=20,choices=MEALS)
    recipe = models.ForeignKey(Recipe,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.day} - {self.meal_type}"