from app.models.property import Property


properties = [

    Property(
        id=1,
        city="Zapopan",
        neighborhood="Puerta de Hierro",
        bedrooms=3,
        bathrooms=2,
        price=5800000,
        description="Luxury apartment close to Andares."
    ),

    Property(
        id=2,
        city="Guadalajara",
        neighborhood="Providencia",
        bedrooms=4,
        bathrooms=3,
        price=7200000,
        description="Large family house."
    ),

    Property(
        id=3,
        city="Zapopan",
        neighborhood="Valle Real",
        bedrooms=2,
        bathrooms=2,
        price=4300000,
        description="Modern condo with amenities."
    )
]