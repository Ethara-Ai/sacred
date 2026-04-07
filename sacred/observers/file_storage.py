#!/usr/bin/env python
# coding=utf-8

import json
import os
import os.path
from pathlib import Path
from typing import Optional
import warnings

from shutil import copyfile, SameFileError

from sacred.commandline_options import cli_option
from sacred.dependencies import get_digest
from sacred.observers.base import RunObserver
from sacred import optional as opt
from sacred.serializer import flatten
from sacred.utils import PathType


DEFAULT_FILE_STORAGE_PRIORITY = 20


class FileStorageObserver(RunObserver):
    VERSION = "FileStorageObserver-0.7.0"

    @classmethod
    def create(cls, *args, **kwargs):
        warnings.warn(
            "FileStorageObserver.create(...) is deprecated. "
            "Please use FileStorageObserver(...) instead.",
            DeprecationWarning,
        )
        return cls(*args, **kwargs)

    def __init__(
        self,
        basedir: PathType,
        resource_dir: Optional[PathType] = None,
        source_dir: Optional[PathType] = None,
        template: Optional[PathType] = None,
        priority: int = DEFAULT_FILE_STORAGE_PRIORITY,
        copy_artifacts: bool = True,
        copy_sources: bool = True,
    ):
        basedir = Path(basedir)
        resource_dir = resource_dir or basedir / "_resources"
        source_dir = source_dir or basedir / "_sources"
        if template is not None:
            if not os.path.exists(template):
                raise FileNotFoundError(
                    "Couldn't find template file '{}'".format(template)
                )
        else:
            template = basedir / "template.html"
            if not template.exists():
                template = None
        self.initialize(
            basedir,
            resource_dir,
            source_dir,
            template,
            priority,
            copy_artifacts,
            copy_sources,
        )

    def initialize(
        self,
        basedir,
        resource_dir,
        source_dir,
        template,
        priority=DEFAULT_FILE_STORAGE_PRIORITY,
        copy_artifacts=True,
        copy_sources=True,
    ):
        pass

    @classmethod
    def create_from(cls, *args, **kwargs):
        pass

    def _maximum_existing_run_id(self):
        pass

    def _make_dir(self, _id):
        pass

    def _make_run_dir(self, _id):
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

    def find_or_save(self, filename, store_dir: Path):
        pass

    def save_json(self, obj, filename):
        pass

    def save_file(self, filename, target_name=None):
        pass

    def save_cout(self):
        pass

    def render_template(self):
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
        if isinstance(other, FileStorageObserver):
            return self.basedir == other.basedir
        return False


@cli_option("-F", "--file_storage")
def file_storage_option(args, run):
    """Add a file-storage observer to the experiment.

    The value of the arguement should be the
    base-directory to write the runs to
    """
    pass
