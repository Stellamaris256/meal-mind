from django.shortcuts import render,get_list_or_404
from planner.models import MealPlan,MealItem
from recipes.models import RecipeIngrdient
from .models import ShoppingList

def generate_list(plan_id):
    plan = MealPlan.objects.get(id=plan_id)
    items = MealPlan.objects.filter(plan=plan)
    combined = {} 

    for item in items :
        ings = RecipeIngrdient.objects.filter(recipe=item.recipe)
        for ing in ings:
            key = (ing.ingredient.name,ing.unit)
            combined[key] = combined.get(key, 0) + ing.quantity

            text = ""
            for (name, unit), qty in combined.items():
                text += f"{qty} {unit} {name}\n"

            sl, created = ShoppingList.objects.get_or_create(plan=plan)
            sl.items = text
            sl.save()

            return sl
        
        def shopping_list_view(request,plan_id):
            sl = generate_list(plan_id)
            return render(request, "shopping/list.html", {"sl": sl})