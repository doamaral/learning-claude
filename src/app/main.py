import random
import re
from enum import Enum
from uuid import uuid4

from faker import Faker
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from app.resources import (
    COUNTRY_NAMES,
    DEFAULT_PREFIXES,
    DEFAULT_QUOTES,
    PREFIXES,
    QUOTES,
)

app = FastAPI(title="Vibe Fake Data API")

LOCALE_PATTERN = re.compile(r"^[a-z]{2}(_[A-Z]{2})?$")


class Sex(str, Enum):
    male = "male"
    female = "female"


class FakeUserRequest(BaseModel):
    sex: Sex
    locale: str = Field(default="pt_BR", examples=["pt_BR", "en_US", "es", "fr_FR"])

    @field_validator("locale")
    @classmethod
    def validate_locale_format(cls, v: str) -> str:
        if not LOCALE_PATTERN.match(v):
            raise ValueError(
                f"Invalid locale format '{v}'. "
                "Expected format: xx or xx_XX (e.g. 'en_US', 'pt_BR')."
            )
        return v


class QuoteResponse(BaseModel):
    text: str
    author: str


class AddressResponse(BaseModel):
    street: str
    number: str
    city: str
    state: str
    zip_code: str
    country: str
    neighborhood: str | None = None


class FakeUserResponse(BaseModel):
    id: str
    sex: str
    locale: str
    prefix: str
    full_name: str
    job: str
    address: AddressResponse
    quote: QuoteResponse


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/uuid")
def generate_uuid():
    return {"uuid": str(uuid4())}


@app.post("/fake-user", response_model=FakeUserResponse)
def generate_fake_user(body: FakeUserRequest):
    sex = body.sex
    locale = body.locale

    try:
        fake = Faker(locale)
    except AttributeError:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported locale '{locale}'. This locale is not available in Faker.",
        )

    prefixes = PREFIXES.get(locale, DEFAULT_PREFIXES)

    if sex == Sex.male:
        first_name = fake.first_name_male()
        prefix = random.choice(prefixes["male"])
    else:
        first_name = fake.first_name_female()
        prefix = random.choice(prefixes["female"])

    last_name = fake.last_name()
    full_name = f"{first_name} {last_name}"

    try:
        state = fake.state()
    except AttributeError:
        state = fake.city()

    address = {
        "street": fake.street_name(),
        "number": fake.building_number(),
        "city": fake.city(),
        "state": state,
        "zip_code": fake.postcode(),
        "country": COUNTRY_NAMES.get(locale, fake.country()),
    }

    if locale == "pt_BR":
        address["neighborhood"] = fake.bairro()

    quotes = QUOTES.get(locale, DEFAULT_QUOTES)

    return {
        "id": str(uuid4()),
        "sex": sex.value,
        "locale": locale,
        "prefix": prefix,
        "full_name": full_name,
        "job": fake.job(),
        "address": address,
        "quote": random.choice(quotes),
    }
