from modeltranslation.translator import translator, TranslationOptions
from .models import Property, Amenity


class PropertyTranslationOptions(TranslationOptions):
    fields = ("title", "description", "city", "address")


class AmenityTranslationOptions(TranslationOptions):
    fields = ("name",)


translator.register(Amenity, AmenityTranslationOptions)
translator.register(Property, PropertyTranslationOptions)
