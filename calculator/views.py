from django.shortcuts import render

DATA = {
    'omlet':{
            "яйца, шт.": 8,
            "молоко, мл.": 0.1,
            "соль, г.": 0.5,
        },
    'pasta':{
        "макароны, гр.": 100,
        "сыр, гр.": 50,
        "помидоры, гр.": 200,
        "соль, гр.": 1.5,
    }
}

def recipe(request, name:str):
    servings = int(request.GET.get('servings', 1))
    context = {}
    recipe = DATA.get(name)
    if recipe:
        context['recipe'] = {
            ingredient: amount * servings
            for ingredient, amount in recipe.items()
        }
    return render(request, "index.html", context) 
