from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_details import ContactDetails, ContactDetailsDict


class Contacts(SdkBaseModel):
    phones: Optional[list[ContactDetails]] = Field(default=UNSET, alias="Phones")
    """List of phone numbers for the results contact."""

    faxes: Optional[list[ContactDetails]] = Field(default=UNSET, alias="Faxes")
    """List of fax addresses for the result contact."""

    websites: Optional[list[ContactDetails]] = Field(default=UNSET, alias="Websites")
    """List of website URLs that belong to the result."""

    emails: Optional[list[ContactDetails]] = Field(default=UNSET, alias="Emails")
    """List of emails for contacts of the result."""


class ContactsDict(TypedDict):
    phones: NotRequired[list[ContactDetailsDict]]
    faxes: NotRequired[list[ContactDetailsDict]]
    websites: NotRequired[list[ContactDetailsDict]]
    emails: NotRequired[list[ContactDetailsDict]]
