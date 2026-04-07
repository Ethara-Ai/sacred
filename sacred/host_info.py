"""Helps to collect information about the host of an experiment."""

import os
import platform
import re
import subprocess
from xml.etree import ElementTree
import warnings
from typing import List

import cpuinfo

from sacred.utils import optional_kwargs_decorator
from sacred.settings import SETTINGS

__all__ = ("host_info_gatherers", "get_host_info", "host_info_getter")

# Legacy global dict of functions that are used
# to collect the host information.
host_info_gatherers = {}


class IgnoreHostInfo(Exception):
    """Used by host_info_getters to signal that this cannot be gathered."""


class HostInfoGetter:
    def __init__(self, getter_function, name):
        self.getter_function = getter_function
        self.name = name

    def __call__(self):
        return self.getter_function()

    def get_info(self):
        pass


def host_info_gatherer(name):
    def wrapper(f):
        pass

    return wrapper


def check_additional_host_info(additional_host_info: List[HostInfoGetter]):
    pass


def get_host_info(additional_host_info: List[HostInfoGetter] = None):
    """Collect some information about the machine this experiment runs on.

    Returns
    -------
    dict
        A dictionary with information about the CPU, the OS and the
        Python version of this machine.

    """
    additional_host_info = additional_host_info or []
    # can't use += because we don't want to modify the mutable argument.
    additional_host_info = additional_host_info + _host_info_gatherers_list
    all_host_info_gatherers = host_info_gatherers.copy()
    for getter in additional_host_info:
        all_host_info_gatherers[getter.name] = getter
    host_info = {}
    for k, v in all_host_info_gatherers.items():
        try:
            host_info[k] = v()
        except IgnoreHostInfo:
            pass
    return host_info


@optional_kwargs_decorator
def host_info_getter(func, name=None):
    """
    The decorated function is added to the process of collecting the host_info.

    This just adds the decorated function to the global
    ``sacred.host_info.host_info_gatherers`` dictionary.
    The functions from that dictionary are used when collecting the host info
    using :py:func:`~sacred.host_info.get_host_info`.

    Parameters
    ----------
    func : callable
        A function that can be called without arguments and returns some
        json-serializable information.
    name : str, optional
        The name of the corresponding entry in host_info.
        Defaults to the name of the function.

    Returns
    -------
    The function itself.

    """
    pass


# #################### Default Host Information ###############################


@host_info_gatherer(name="hostname")
def _hostname():
    pass


@host_info_gatherer(name="os")
def _os():
    pass


@host_info_gatherer(name="python_version")
def _python_version():
    pass


@host_info_gatherer(name="cpu")
def _cpu():
    pass


@host_info_gatherer(name="gpus")
def _gpus():
    pass


@host_info_gatherer(name="ENV")
def _environment():
    pass


_host_info_gatherers_list = [_hostname, _os, _python_version, _cpu, _gpus, _environment]

# ################### Get CPU Information ###############################


def _get_cpu_by_sysctl():
    pass


def _get_cpu_by_proc_cpuinfo():
    pass


def _get_cpu_by_pycpuinfo():
    pass
