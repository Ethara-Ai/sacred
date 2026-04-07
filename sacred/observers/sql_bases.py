import hashlib
import json
import os

import sqlalchemy as sa
from sqlalchemy.ext.declarative import declarative_base

from sacred.dependencies import get_digest
from sacred.serializer import restore


Base = declarative_base()


class Source(Base):
    __tablename__ = "source"

    @classmethod
    def get_or_create(cls, filename, md5sum, session, basedir):
        pass

    source_id = sa.Column(sa.Integer, primary_key=True)
    filename = sa.Column(sa.String(256))
    md5sum = sa.Column(sa.String(32))
    content = sa.Column(sa.Text)

    def to_json(self):
        return {"filename": self.filename, "md5sum": self.md5sum}


class Repository(Base):
    __tablename__ = "repository"

    @classmethod
    def get_or_create(cls, url, commit, dirty, session):
        pass

    repository_id = sa.Column(sa.Integer, primary_key=True)
    url = sa.Column(sa.String(2048))
    commit = sa.Column(sa.String(40))
    dirty = sa.Column(sa.Boolean)

    def to_json(self):
        return {"url": self.url, "commit": self.commit, "dirty": self.dirty}


class Dependency(Base):
    __tablename__ = "dependency"

    @classmethod
    def get_or_create(cls, dep, session):
        pass

    dependency_id = sa.Column(sa.Integer, primary_key=True)
    name = sa.Column(sa.String(32))
    version = sa.Column(sa.String(16))

    def to_json(self):
        return "{}=={}".format(self.name, self.version)


class Artifact(Base):
    __tablename__ = "artifact"

    @classmethod
    def create(cls, name, filename):
        with open(filename, "rb") as f:
            return cls(filename=name, content=f.read())

    artifact_id = sa.Column(sa.Integer, primary_key=True)
    filename = sa.Column(sa.String(64))
    content = sa.Column(sa.LargeBinary)

    run_id = sa.Column(sa.String(24), sa.ForeignKey("run.run_id"))
    run = sa.orm.relationship("Run", backref=sa.orm.backref("artifacts"))

    def to_json(self):
        return {"_id": self.artifact_id, "filename": self.filename}


class Resource(Base):
    __tablename__ = "resource"

    @classmethod
    def get_or_create(cls, filename, session):
        pass

    resource_id = sa.Column(sa.Integer, primary_key=True)
    filename = sa.Column(sa.String(256))
    md5sum = sa.Column(sa.String(32))
    content = sa.Column(sa.LargeBinary)

    def to_json(self):
        return {"filename": self.filename, "md5sum": self.md5sum}


class Host(Base):
    __tablename__ = "host"

    @classmethod
    def get_or_create(cls, host_info, session):
        pass

    host_id = sa.Column(sa.Integer, primary_key=True)
    cpu = sa.Column(sa.String(64))
    hostname = sa.Column(sa.String(64))
    os = sa.Column(sa.String(16))
    os_info = sa.Column(sa.String(64))
    python_version = sa.Column(sa.String(16))

    def to_json(self):
        return {
            "cpu": self.cpu,
            "hostname": self.hostname,
            "os": [self.os, self.os_info],
            "python_version": self.python_version,
        }


experiment_source_association = sa.Table(
    "experiments_sources",
    Base.metadata,
    sa.Column("experiment_id", sa.Integer, sa.ForeignKey("experiment.experiment_id")),
    sa.Column("source_id", sa.Integer, sa.ForeignKey("source.source_id")),
)

experiment_repository_association = sa.Table(
    "experiments_repositories",
    Base.metadata,
    sa.Column("experiment_id", sa.Integer, sa.ForeignKey("experiment.experiment_id")),
    sa.Column("repository_id", sa.Integer, sa.ForeignKey("repository.repository_id")),
)

experiment_dependency_association = sa.Table(
    "experiments_dependencies",
    Base.metadata,
    sa.Column("experiment_id", sa.Integer, sa.ForeignKey("experiment.experiment_id")),
    sa.Column("dependency_id", sa.Integer, sa.ForeignKey("dependency.dependency_id")),
)


class Experiment(Base):
    __tablename__ = "experiment"

    @classmethod
    def get_or_create(cls, ex_info, session):
        pass

    experiment_id = sa.Column(sa.Integer, primary_key=True)
    name = sa.Column(sa.String(32))
    md5sum = sa.Column(sa.String(32))
    base_dir = sa.Column(sa.String(64))
    sources = sa.orm.relationship(
        "Source", secondary=experiment_source_association, backref="experiments"
    )
    repositories = sa.orm.relationship(
        "Repository", secondary=experiment_repository_association, backref="experiments"
    )
    dependencies = sa.orm.relationship(
        "Dependency", secondary=experiment_dependency_association, backref="experiments"
    )

    def to_json(self):
        return {
            "name": self.name,
            "base_dir": self.base_dir,
            "sources": [s.to_json() for s in self.sources],
            "repositories": [r.to_json() for r in self.repositories],
            "dependencies": [d.to_json() for d in self.dependencies],
        }


run_resource_association = sa.Table(
    "runs_resources",
    Base.metadata,
    sa.Column("run_id", sa.String(24), sa.ForeignKey("run.run_id")),
    sa.Column("resource_id", sa.Integer, sa.ForeignKey("resource.resource_id")),
)


class Run(Base):
    __tablename__ = "run"
    id = sa.Column(sa.Integer, primary_key=True)

    run_id = sa.Column(sa.String(24), unique=True)

    command = sa.Column(sa.String(64))

    # times
    start_time = sa.Column(sa.DateTime)
    heartbeat = sa.Column(sa.DateTime)
    stop_time = sa.Column(sa.DateTime)
    queue_time = sa.Column(sa.DateTime)

    # meta info
    priority = sa.Column(sa.Float)
    comment = sa.Column(sa.Text)

    fail_trace = sa.Column(sa.Text)

    # Captured out
    # TODO: move to separate table?
    captured_out = sa.Column(sa.Text)

    # Configuration & info
    # TODO: switch type to json if possible
    config = sa.Column(sa.Text)
    info = sa.Column(sa.Text)

    status = sa.Column(
        sa.Enum(
            "RUNNING",
            "COMPLETED",
            "INTERRUPTED",
            "TIMEOUT",
            "FAILED",
            "QUEUED",
            name="status_enum",
        )
    )

    host_id = sa.Column(sa.Integer, sa.ForeignKey("host.host_id"))
    host = sa.orm.relationship("Host", backref=sa.orm.backref("runs"))

    experiment_id = sa.Column(sa.Integer, sa.ForeignKey("experiment.experiment_id"))
    experiment = sa.orm.relationship("Experiment", backref=sa.orm.backref("runs"))

    # artifacts = backref
    resources = sa.orm.relationship(
        "Resource", secondary=run_resource_association, backref="runs"
    )

    result = sa.Column(sa.Float)

    def to_json(self):
        return {
            "_id": self.run_id,
            "command": self.command,
            "start_time": self.start_time,
            "heartbeat": self.heartbeat,
            "stop_time": self.stop_time,
            "queue_time": self.queue_time,
            "status": self.status,
            "result": self.result,
            "meta": {"comment": self.comment, "priority": self.priority},
            "resources": [r.to_json() for r in self.resources],
            "artifacts": [a.to_json() for a in self.artifacts],
            "host": self.host.to_json(),
            "experiment": self.experiment.to_json(),
            "config": restore(json.loads(self.config)),
            "captured_out": self.captured_out,
            "fail_trace": self.fail_trace,
        }
