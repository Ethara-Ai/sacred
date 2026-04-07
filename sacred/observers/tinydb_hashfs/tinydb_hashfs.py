#!/usr/bin/env python
# coding=utf-8

from __future__ import division, print_function, unicode_literals, absolute_import

import os
import textwrap
import uuid
from collections import OrderedDict
import warnings

from sacred.__about__ import __version__
from sacred.commandline_options import cli_option
from sacred.observers import RunObserver


class TinyDbObserver(RunObserver):

    VERSION = "TinyDbObserver-{}".format(__version__)

    @classmethod
    def create(cls, path="./runs_db", overwrite=None):
        warnings.warn(
            "TinyDbObserver.create(...) is deprecated. "
            "Please use TinyDbObserver(...) instead.",
            DeprecationWarning,
        )
        return cls(path, overwrite)

    def __init__(self, path="./runs_db", overwrite=None):
        from .bases import get_db_file_manager

        root_dir = os.path.abspath(path)
        os.makedirs(root_dir, exist_ok=True)

        db, fs = get_db_file_manager(root_dir)
        self.db = db
        self.runs = db.table("runs")
        self.fs = fs
        self.overwrite = overwrite
        self.run_entry = {}
        self.db_run_id = None
        self.root = root_dir

    @classmethod
    def create_from(cls, db, fs, overwrite=None, root=None):
        """Instantiate a TinyDbObserver with an existing db and filesystem."""
        pass

    def save(self):
        """Insert or update the current run entry."""
        pass

    def save_sources(self, ex_info):
        pass

    def queued_event(
        self, ex_info, command, host_info, queue_time, config, meta_info, _id
    ):
        raise NotImplementedError(
            "queued_event method is not implemented for" " local TinyDbObserver."
        )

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

    def __eq__(self, other):
        if isinstance(other, TinyDbObserver):
            return self.runs.all() == other.runs.all()
        return False


@cli_option("-t", "--tiny_db")
def tiny_db_option(args, run):
    """Add a TinyDB Observer to the experiment.

    The argument is the path to be given to the TinyDbObserver.
    """
    pass


class TinyDbReader:
    def __init__(self, path):
        from .bases import get_db_file_manager

        root_dir = os.path.abspath(path)
        if not os.path.exists(root_dir):
            raise IOError("Path does not exist: %s" % path)

        db, fs = get_db_file_manager(root_dir)

        self.db = db
        self.runs = db.table("runs")
        self.fs = fs

    def search(self, *args, **kwargs):
        """Wrapper to TinyDB's search function."""
        pass

    def fetch_files(self, exp_name=None, query=None, indices=None):
        """Return Dictionary of files for experiment name or query.

        Returns a list of one dictionary per matched experiment. The
        dictionary is of the following structure

            {
              'exp_name': 'scascasc',
              'exp_id': 'dqwdqdqwf',
              'date': datatime_object,
              'sources': [ {'filename': filehandle}, ..., ],
              'resources': [ {'filename': filehandle}, ..., ],
              'artifacts': [ {'filename': filehandle}, ..., ]
            }

        """
        pass

    def fetch_report(self, exp_name=None, query=None, indices=None):

        pass

    def fetch_metadata(self, exp_name=None, query=None, indices=None):
        """Return all metadata for matching experiment name, index or query."""
        pass

    def _dict_to_indented_list(self, d):

        pass

    def _indent(self, message, prefix):
        """Wrapper for indenting strings in Python 2 and 3."""
        pass
