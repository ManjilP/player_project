from django.utils.text import slugify

def create_unique_player_slug(name, model):
    """
    Generate a unique slug for a player based on the name.
    Appends a number if a slug already exists.
    `model` should be the Player model.
    """
    base_slug = slugify(name)
    slug = base_slug
    count = 1

    while model.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{count}"
        count += 1

    return slug