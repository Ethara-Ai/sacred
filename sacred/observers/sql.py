#!/usr/bin/env python
# coding=utf-8

import json
from threading import Lock
import warnings

from sacred.commandline_options import cli_option
from sacred.observers.base import RunObserver
from sacred.serializer import flatten

DEFAULT_SQL_PRIORITY = 40


# ############################# Observer #################################### #


class SqlObserver(RunObserver):
    @classmethod
    def create(cls, url, echo=False, priority=DEFAULT_SQL_PRIORITY):
        warnings.warn(
            "SqlObserver.create(...) is deprecated. Please use"
            " SqlObserver(...) instead.",
            DeprecationWarning,
        )
        return cls(url, echo, priority)

    def __init__(self, url, echo=False, priority=DEFAULT_SQL_PRIORITY):
        from sqlalchemy.orm import sessionmaker, scoped_session
        import sqlalchemy as sa

        engine = sa.create_engine(url, echo=echo)
        session_factory = sessionmaker(bind=engine)
        # make session thread-local to avoid problems with sqlite (see #275)
        session = scoped_session(session_factory)
        self.engine = engine
        self.session = session
        self.priority = priority
        self.run = None
        self.lock = Lock()

    @classmethod
    def create_from(cls, engine, session, priority=DEFAULT_SQL_PRIORITY):
        """Instantiate a SqlObserver with an existing engine and session."""
        pass

    def started_event(
        self, ex_info, command, host_info, start_time, config, meta_info, _id
    ):
        pass

    def queued_event(
        self, ex_info, command, host_info, queue_time, config, meta_info, _id
    ):
        pass

    def _add_event(
        self, ex_info, command, host_info, config, meta_info, _id, status, **kwargs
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

    def save(self):
        pass

    def query(self, _id):
        pass

    def __eq__(self, other):
        if isinstance(other, SqlObserver):
            # fixme: this will probably fail to detect two equivalent engines
            return self.engine == other.engine and self.session == other.session
        return False


# ######################## Commandline Option ############################### #


@cli_option("-s", "--sql")
def sql_option(args, run):
    """Add a SQL Observer to the experiment.

    The typical form is: dialect://username:password@host:port/database
    """
    pass
