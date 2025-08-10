import spacy
import re

nlp = spacy.load("pt_core_news_sm")

BRANDS = ['toyota', 'ford', 'chevrolet', 'honda', 'volkswagen']
FUEL_TYPES = ['gasolina', 'etanol', 'diesel', 'elétrico']
BODY_STYLES = ['suv', 'sedã', 'hatch', 'picape', 'perua']
TRANSMISSIONS = ['automático', 'manual']
COLORS = ['preto', 'branco', 'prata', 'azul', 'vermelho']


def parse_user_input(text):
    doc = nlp(text.lower())
    filters = {}

    for brand in BRANDS:
        if brand in text:
            filters['brand'] = brand.capitalize()

    for fuel in FUEL_TYPES:
        if fuel in text:
            filters['fuel_type'] = fuel.capitalize()

    for style in BODY_STYLES:
        if style in text:
            filters['car_body'] = style

    for trans in TRANSMISSIONS:
        if trans in text:
            filters['transmission'] = trans

    for color in COLORS:
        if color in text:
            filters['color'] = color.capitalize()

    for ent in doc.ents:
        if ent.label_ == "DATE":
            match = re.search(r'\b(19[9][0-9]|20[0-2][0-9]|2030)\b', ent.text)
            if match:
                filters['year'] = int(match.group())

    if "econômico" in text or "não beba muito" in text:
        filters['economy'] = True
    if "modelo novo" in text or "recente" in text:
        filters['recent'] = True
    if "barato" in text or "não muito caro" in text:
        filters['budget'] = True

    return filters
