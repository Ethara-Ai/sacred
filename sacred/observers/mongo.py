from typing import Optional, Union
import mimetypes
import os.path
import pickle
import re
import sys
import time
from tempfile import NamedTemporaryFile
import warnings

import sacred.optional as opt
from sacred.commandline_options import cli_option
from sacred.dependencies import get_digest
from sacred.observers.base import RunObserver
from sacred.observers.queue import QueueObserver
from sacred.serializer import flatten
from sacred.utils import ObserverError, PathType
import pkg_resources

DEFAULT_MONGO_PRIORITY = 30

# This ensures consistent mimetype detection across platforms.
mimetype_detector = mimetypes.MimeTypes(
    filenames=[pkg_resources.resource_filename("sacred", "data/mime.types")]
)


def force_valid_bson_key(key):
    pass


def force_bson_encodeable(obj):
    pass


class MongoObserver(RunObserver):
    COLLECTION_NAME_BLACKLIST = {
        "fs.files",
        "fs.chunks",
        "_properties",
        "system.indexes",
        "search_space",
        "search_spaces",
    }
    VERSION = "MongoObserver-0.7.0"

    @classmethod
    def create(cls, *args, **kwargs):
        warnings.warn(
            "MongoObserver.create(...) is deprecated. "
            "Please use MongoObserver(...) instead.",
            DeprecationWarning,
        )
        return cls(*args, **kwargs)

    def __init__(
        self,
        url: Optional[str] = None,
        db_name: str = "sacred",
        collection: str = "runs",
        collection_prefix: str = "",
        overwrite: Optional[Union[int, str]] = None,
        priority: int = DEFAULT_MONGO_PRIORITY,
        client: Optional["pymongo.MongoClient"] = None,
        failure_dir: Optional[PathType] = None,
        **kwargs,
    ):
        """Initializer for MongoObserver.

        Parameters
        ----------
        url
            Mongo URI to connect to.
        db_name
            Database to connect to.
        collection
            Collection to write the runs to. (default: "runs").
            **DEPRECATED**, please use collection_prefix instead.
        collection_prefix
            Prefix the runs and metrics collection,
            i.e. runs will be stored to PREFIX_runs, metrics to PREFIX_metrics.
            If empty runs are stored to 'runs', metrics to 'metrics'.
        overwrite
            _id of a run that should be overwritten.
        priority
            (default 30)
        client
            Client to connect to. Do not use client and URL together.
        failure_dir
            Directory to save the run of a failed observer to.
        """
        import pymongo
        import gridfs

        if client is not None:
            if not isinstance(client, pymongo.MongoClient):
                raise ValueError(
                    "client needs to be a pymongo.MongoClient, "
                    "but is {} instead".format(type(client))
                )
            if url is not None:
                raise ValueError("Cannot pass both a client and a url.")
        else:
            client = pymongo.MongoClient(url, **kwargs)

        self._client = client
        database = client[db_name]
        if collection != "runs":
            # the 'old' way of setting a custom collection name
            # still works as before for backward compatibility
            warnings.warn(
                'Argument "collection" is deprecated. '
                'Please use "collection_prefix" instead.',
                DeprecationWarning,
            )
            if collection_prefix != "":
                raise ValueError("Cannot pass both collection and a collection prefix.")
            runs_collection_name = collection
            metrics_collection_name = "metrics"
        else:
            if collection_prefix != "":
                # separate prefix from 'runs' / 'collections' by an underscore.
                collection_prefix = "{}_".format(collection_prefix)

            runs_collection_name = "{}runs".format(collection_prefix)
            metrics_collection_name = "{}metrics".format(collection_prefix)

        if runs_collection_name in MongoObserver.COLLECTION_NAME_BLACKLIST:
            raise KeyError(
                'Collection name "{}" is reserved. '
                "Please use a different one.".format(runs_collection_name)
            )

        if metrics_collection_name in MongoObserver.COLLECTION_NAME_BLACKLIST:
            raise KeyError(
                'Collection name "{}" is reserved. '
                "Please use a different one.".format(metrics_collection_name)
            )

        runs_collection = database[runs_collection_name]
        metrics_collection = database[metrics_collection_name]
        fs = gridfs.GridFS(database)
        self.initialize(
            runs_collection,
            fs,
            overwrite=overwrite,
            metrics_collection=metrics_collection,
            failure_dir=failure_dir,
            priority=priority,
        )

    def initialize(
        self,
        runs_collection,
        fs,
        overwrite=None,
        metrics_collection=None,
        failure_dir=None,
        priority=DEFAULT_MONGO_PRIORITY,
    ):
        pass

    @classmethod
    def create_from(cls, *args, **kwargs):
        pass

    def queued_event(
        self, ex_info, command, host_info, queue_time, config, meta_info, _id
    ):
        pass

    def started_event(
        self, ex_info, command, host_info, start_time, config, meta_info, _id
    ):
        pass

    def heartbeat_event(self, info, captured_out, beat_time, result):
        pass

    def completed_event(self, stop_time, result):
        pass

    def interrupted_event(self, interrupt_time, status):
        pass

    def failed_event(self, fail_time, fail_trace):
        pass

    def resource_event(self, filename):
        pass

    def artifact_event(self, name, filename, metadata=None, content_type=None):
        pass

    @staticmethod
    def _try_to_detect_content_type(filename):
        pass

    def log_metrics(self, metrics_by_name, info):
        """Store new measurements to the database.

        Take measurements and store them into
        the metrics collection in the database.
        Additionally, reference the metrics
        in the info["metrics"] dictionary.
        """
        pass

    def insert(self):
        pass

    def save(self):
        pass

    def final_save(self, attempts):
        pass

    def save_sources(self, ex_info):
        pass

    def __eq__(self, other):
        if isinstance(other, MongoObserver):
            return self.runs == other.runs
        return False


@cli_option("-m", "--mongo_db")
def mongo_db_option(args, run):
    """Add a MongoDB Observer to the experiment.

    The argument value is the database specification.
    Should be in the form:

    `[host:port:]db_name[.collection[:id]][!priority]`
    """
    pass


def get_pattern():
    pass


def parse_mongo_db_arg(mongo_db):
    pass


class QueueCompatibleMongoObserver(MongoObserver):
    def log_metrics(self, metric_name, metrics_values, info):
        """Store new measurements to the database.

        Take measurements and store them into
        the metrics collection in the database.
        Additionally, reference the metrics
        in the info["metrics"] dictionary.
        """
        pass

    def save(self):
        pass

    def final_save(self, attempts):
        pass


class QueuedMongoObserver(QueueObserver):
    """MongoObserver that uses a fault-tolerant background process."""

    @classmethod
    def create(cls, *args, **kwargs):
        warnings.warn(
            "QueuedMongoObserver.create(...) is deprecated. "
            "Please use QueuedMongoObserver(...) instead.",
            DeprecationWarning,
        )
        return cls(*args, **kwargs)

    def __init__(
        self,
        interval: float = 20.0,
        retry_interval: float = 10.0,
        url: Optional[str] = None,
        db_name: str = "sacred",
        collection: str = "runs",
        overwrite: Optional[Union[int, str]] = None,
        priority: int = DEFAULT_MONGO_PRIORITY,
        client: Optional["pymongo.MongoClient"] = None,
        **kwargs,
    ):
        """Initializer for MongoObserver.

        Parameters
        ----------
        interval
            The interval in seconds at which the background thread is woken up to
            process new events.
        retry_interval
            The interval in seconds to wait if an event failed to be processed.
        url
            Mongo URI to connect to.
        db_name
            Database to connect to.
        collection
            Collection to write the runs to. (default: "runs").
        overwrite
            _id of a run that should be overwritten.
        priority
            (default 30)
        client
            Client to connect to. Do not use client and URL together.
        failure_dir
            Directory to save the run of a failed observer to.
        """
        super().__init__(
            QueueCompatibleMongoObserver(
                url=url,
                db_name=db_name,
                collection=collection,
                overwrite=overwrite,
                priority=priority,
                client=client,
                **kwargs,
            ),
            interval=interval,
            retry_interval=retry_interval,
        )
