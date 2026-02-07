from django.db import models
from django.db import Recipe, Ingredient

class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to = 'recipes/', blank = True, null = True)
    cook_time = models.IntegerField()

    def __str__(self):
        return self.title
    
    class Integredient(models.Model):
        name = models.CharField(max_length=100)

        def __str__(self):
            return self.name
        
    class RecipeIngredient(models.Model):
        recipe = models.ForeignKey(Recipe,on_delete=models.CASCADE)
        ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
        quantity = models.FloatField()
        unit = models.CharField(max_length=20)

        def __str__(self):
            return f"{self.quantity}{self.unit} {self.ingredient.name}"

    