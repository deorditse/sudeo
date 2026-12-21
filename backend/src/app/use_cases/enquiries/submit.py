import re
import time
from collections.abc import Callable

from domain.enquiries.entities import Enquiry
from domain.services.enquiries import Accepted, EnquiryStore


class SubmitEnquiry:
    def __init__(self, store: EnquiryStore, clock: Callable[[], float] = time.time):
        self.store = store
        self.clock = clock

    def execute(self, payload: dict, key: str, client: str) -> Accepted:
        if not isinstance(key, str) or not re.fullmatch(r"[A-Za-z0-9._:-]{8,128}", key):
            raise ValueError("Invalid idempotency key")
        enquiry = Enquiry.from_mapping(payload)
        return self.store.accept(enquiry, key, client, self.clock())
