from django.shortcuts import render


DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'sandwich': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
}

def show_recipe(request, dish):
    recipe = DATA.get(dish)
    if not recipe:
        return render(request, "calculator/index.html", {'recipe': None})
    adjusted_recipe = recipe.copy()
    servings = request.GET.get("servings")

    if servings:
        try:
            servings = int(servings)
            if servings > 0:
                for ingredient in adjusted_recipe:
                    adjusted_recipe[ingredient] *= servings
        except (ValueError, TypeError):
            pass

    context = {
        'name': dish,
        'recipe': adjusted_recipe
    }

    return render(request, 'calculator/index.html', context)