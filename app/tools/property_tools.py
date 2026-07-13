from langchain_core.tools import tool

from app.database.fake_db import properties


@tool
def search_properties(city: str):

    """
    Search available properties by city.
    """

    results = []

    for property in properties:

        if property.city.lower() == city.lower():

            results.append(property.model_dump())

    return results