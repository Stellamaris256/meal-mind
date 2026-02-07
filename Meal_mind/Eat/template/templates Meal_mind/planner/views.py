from django.shortcuts import render, redirect
from .models import MealPlan, MealItem
from recipes.models import Recipe
import datetime

def planner_view(request):
    plan, created = MealPlan.objects.get_or_create(
        week_of=datetime.date.today()
    )
    items = MealItem.objects.filter(plan=plan)
    recipes = Recipe.objects.all()

    if request.method == "POST":
        day = request.POST["day"]
        meal_type = request.POST["meal_type"]
        recipe_id = request.POST["recipe"]
        MealItem.objects.create(
            plan=plan,
            day=day,
            meal_type=meal_type,
            recipe_id=recipe_id
        )
        return redirect("/planer/")
    
    return render(request, "planner/planner.html",{
        "plan":plan,
        "items":items,
        "recipes":recipes,
    })