import json
import os
import os.path
import re
from typing import Optional

from sacred.commandline_options import cli_option
from sacred.dependencies import get_digest
from sacred.observers.base import RunObserver
from sacred.serializer import flatten
from sacred.utils import PathType

DEFAULT_GCS_PRIORITY = 20


def _is_valid_bucket(bucket_name: str):
    """Validates correctness of bucket naming.

    Reference: https://cloud.google.com/storage/docs/naming
    """
    pass


def gcs_join(*args):
    pass


class GoogleCloudStorageObserver(RunObserver):
    VERSION = "GoogleCloudStorageObserver-0.1.0"

    def __init__(
        self,
        bucket: str,
        basedir: PathType,
        resource_dir: Optional[PathType] = None,
        source_dir: Optional[PathType] = None,
        priority: Optional[int] = DEFAULT_GCS_PRIORITY,
    ):
        """Constructor for a GoogleCloudStorageObserver object.

        Run when the object is first created,
        before it's used within an experiment.

        Parameters
        ----------
        bucket
            The name of the bucket you want to store results in.
            Needs to be a valid bucket name without 'gs://'
        basedir
            The relative path inside your bucket where you want this experiment to store results
        resource_dir
            Where to store resources for this experiment. By
            default, will be <basedir>/_resources
        source_dir
            Where to store code sources for this experiment. By
            default, will be <basedir>/sources
        priority
            The priority to assign to this observer if
            multiple observers are present
        """
        if not _is_valid_bucket(bucket):
            raise ValueError(
                "Your chosen bucket name doesn't follow Google Cloud Storage bucket naming rules"
            )
        resource_dir = resource_dir or "/".join([basedir, "_resources"])
        source_dir = source_dir or "/".join([basedir, "_sources"])

        self.basedir = basedir
        self.bucket_id = bucket

        self.resource_dir = resource_dir
        self.source_dir = source_dir
        self.priority = priority
        self.dir = None
        self.run_entry = None
        self.config = None
        self.info = None
        self.cout = ""
        self.cout_write_cursor = 0
        self.saved_metrics = {}

        from google.cloud import storage
        import google.auth.exceptions

        try:
            client = storage.Client()
        except google.auth.exceptions.DefaultCredentialsError as e:
            raise ConnectionError(
                "Could not create Google Cloud Storage observer, are you "
                "sure that you have set environment variable GOOGLE_APPLICATION_CREDENTIALS?"
            ) from e

        self.bucket = client.bucket(bucket)

    def _objects_exist_in_dir(self, prefix):
        # This should be run after you've confirmed the bucket
        # exists, and will error out if it does not exist
        pass

    def _list_gcs_subdirs(self, prefix=None):
        pass

    def _determine_run_dir(self, _id):
        pass

    def queued_event(
        self, ex_info, command, host_info, queue_time, config, meta_info, _id
    ):
        pass

    def save_sources(self, ex_info):
        pass

    def started_event(
        self, ex_info, command, host_info, start_time, config, meta_info, _id
    ):

        pass

    def find_or_save(self, filename, store_dir):
        pass

    def put_data(self, key, binary_data):
        pass

    def save_json(self, obj, filename):
        pass

    def save_file(self, filename, target_name=None):
        pass

    def save_file_to_base(self, filename, target_name=None):
        pass

    def save_directory(self, source_dir, target_name):
        pass

    def save_cout(self):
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

    def log_metrics(self, metrics_by_name, info):
        """Store new measurements into metrics.json."""
        pass

    def __eq__(self, other):
        if isinstance(other, GoogleCloudStorageObserver):
            return self.bucket_id == other.bucket_id and self.basedir == other.basedir
        else:
            return False


@cli_option("-G", "--gcs")
def gcs_option(args, run):
    """Add a Google Cloud Storage File observer to the experiment.

    The argument value should be `gs://<bucket>/path/to/exp`.
    """
    pass
