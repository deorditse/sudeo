import time
from collections.abc import Callable

from sudeo_backend.modules.enquiries.application.ports import Mailer, OutboxStore


class DeliverNext:
    def __init__(self, store: OutboxStore, mailer: Mailer, clock: Callable[[], float] = time.time):
        self.store = store
        self.mailer = mailer
        self.clock = clock

    def execute(self) -> bool:
        job = self.store.claim(self.clock())
        if job is None:
            return False
        try:
            self.mailer.send(job.enquiry, job.id)
        except Exception:
            self.store.complete(job, False, self.clock())
        else:
            self.store.complete(job, True, self.clock())
        return True
