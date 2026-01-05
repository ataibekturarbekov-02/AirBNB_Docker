
from .models import Property, Review, Amenity
from modeltranslation.translator import TranslationOptions,register

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)


@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('name',)

