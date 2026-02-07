from django.db import models
from planner.models import MealPlan

class ShoppingList(models.Model):
    plan = models.OneToOneField(MealPlan,on_delete=models.CASCADE)
    items = models.TextField()

    def __str__(self):
        return f"Shopping List{self.plan.weekk_of}"