# pydantic_product.py
# Tonight's notes (30 Dec): Pydantic = a bouncer for data.
#
# Players:
#   - BaseModel: the toolkit/parent class from the pydantic library.
#     Inheriting from it gives your class free powers like
#     model_json_schema() and model_validate_json().
#   - Your class (Product): the guest list. Field names + types = the rules.
#   - The LLM: sends back raw text (a string) that SHOULD be JSON.
#   - model_validate_json(raw): the bouncer at the door. Parses the text,
#     checks every field against the class, and either hands back a clean
#     Product object or raises ValidationError.
#   - ValidationError: the "you're not on the list" slip. Caught in except.
#
# Flow with a real LLM:
#   schema = Product.model_json_schema()   -> class turned into JSON the LLM can read
#   prompt = text + json.dumps(schema)     -> tells the LLM the exact shape to reply in
#   raw = call_llm(prompt)                 -> ONLY place anything goes out to the LLM
#   Product.model_validate_json(raw)       -> checks the REPLY, never the prompt
#   on ValidationError: add the bad reply + error to the prompt, retry (max 3)
#
# When the bouncer throws ValidationError:
#   1. Reply isn't valid JSON (cut off by max_tokens, or "Sure, here's..." before it)
#   2. A required field is missing
#   3. A value can't be converted ("ten bucks" or "$10" for a float)
#   Extra fields (like "color") are quietly ignored by default.
#
# Coercion: "69" or 69 for a float field becomes 69.0 automatically.

import json  # not used yet; needed later for json.dumps(schema) in the prompt
from pydantic import BaseModel, ValidationError


class Product(BaseModel):
    name: str
    price: float
    # Two Nones, two jobs:
    #   float | None -> IF discount shows up, it can be a number OR null
    #   = None       -> discount can be LEFT OUT entirely; bouncer fills in None
    # Without "= None", Pydantic v2 still demands the field be present.
    discount: float | None = None


class Catalog(BaseModel):
    # Wrapper: one field holding a list where EVERY item must pass as a Product.
    # Fields go in the class body; the brackets after the class name are only for the parent.
    # Tradeoff: one LLM call for the whole batch (cheaper, faster),
    # but one bad item bounces the entire catalog. One-by-one is slower but fails small.
    products: list[Product]


print(Catalog(products=[
    {"name": "Laptop", "price": 999.5},
    {"name": "Earphones", "price": "69"},   # string "69" coerced to 69.0
]))