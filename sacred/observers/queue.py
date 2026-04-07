from collections import namedtuple
from queue import Queue
from sacred.observers.base import RunObserver
from sacred.utils import IntervalTimer
import traceback
import logging

logger = logging.getLogger(__name__)

WrappedEvent = namedtuple("WrappedEvent", "name args kwargs")


class QueueObserver(RunObserver):
    """Wraps any observer and puts processing of events in the background.

    If the covered observer fails to process an event, the queue observer
    will retry until it works. This is useful for observers that rely on
    external services like databases that might become temporarily
    unavailable.
    """

    def __init__(
        self,
        covered_observer: RunObserver,
        interval: float = 20.0,
        retry_interval: float = 10.0,
    ):
        """Initialize QueueObserver.

        Parameters
        ----------
        covered_observer
            The real observer that is being wrapped.
        interval
            The interval in seconds at which the background thread is woken up to process new events.
        retry_interval
            The interval in seconds to wait if an event failed to be processed.
        """
        self._covered_observer = covered_observer
        self._retry_interval = retry_interval
        self._interval = interval
        self._queue = None
        self._worker = None
        self._stop_worker_event = None
        logger.debug("just testing")

    def queued_event(self, *args, **kwargs):
        pass

    def started_event(self, *args, **kwargs):
        pass

    def heartbeat_event(self, *args, **kwargs):
        pass

    def completed_event(self, *args, **kwargs):
        pass

    def interrupted_event(self, *args, **kwargs):
        pass

    def failed_event(self, *args, **kwargs):
        pass

    def resource_event(self, *args, **kwargs):
        pass

    def artifact_event(self, *args, **kwargs):
        pass

    def log_metrics(self, metrics_by_name, info):
        pass

    def _run(self):
        """Empty the queue every interval."""
        pass

    def join(self):
        if self._queue is not None:
            self._queue.join()
            self._stop_worker_event.set()
            self._worker.join(timeout=10)

    def __getattr__(self, item):
        return getattr(self._covered_observer, item)

    def __eq__(self, other):
        return self._covered_observer == other
