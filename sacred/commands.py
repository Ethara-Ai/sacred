#!/usr/bin/env python
# coding=utf-8
"""Defines the stock-commands that every sacred experiment ships with."""
import copy

import pprint
import pydoc
import re
from collections import namedtuple, OrderedDict

from colorama import Fore, Style

from sacred.config import save_config_file
from sacred.serializer import flatten
from sacred.utils import PATHCHANGE, iterate_flattened_separately

__all__ = (
    "print_config",
    "print_dependencies",
    "save_config",
    "help_for_command",
    "print_named_configs",
)

COLOR_DIRTY = Fore.RED
COLOR_TYPECHANGED = Fore.RED  # prepend Style.BRIGHT for bold
COLOR_ADDED = Fore.GREEN
COLOR_MODIFIED = Fore.BLUE
COLOR_DOC = Style.DIM
ENDC = Style.RESET_ALL  # '\033[0m'

LEGEND = (
    "("
    + COLOR_MODIFIED
    + "modified"
    + ENDC
    + ", "
    + COLOR_ADDED
    + "added"
    + ENDC
    + ", "
    + COLOR_TYPECHANGED
    + "typechanged"
    + ENDC
    + ", "
    + COLOR_DOC
    + "doc"
    + ENDC
    + ")"
)

ConfigEntry = namedtuple("ConfigEntry", "key value added modified typechanged doc")
PathEntry = namedtuple("PathEntry", "key added modified typechanged doc")


PRINTER = pprint.PrettyPrinter()


def print_config(_run):
    """
    Print the updated configuration and exit.

    Text is highlighted:
      green:  value modified
      blue:   value added
      red:    value modified but type changed
    """
    pass


def _format_named_config(indent, path, named_config):
    pass


def _format_named_configs(named_configs, indent=2):
    pass


def print_named_configs(ingredient):  # noqa: D202
    """Returns a command that prints named configs recursively.

    The command function prints the available named configs for the
    ingredient and all sub-ingredients and exits.

    Example
    -------
    The output is highlighted:
        white: config names
        grey:  doc
    """
    pass


def help_for_command(command):
    """Get the help text (signature + docstring) for a command (function)."""
    help_text = pydoc.text.document(command)
    # remove backspaces
    return re.subn(".\\x08", "", help_text)[0]


def print_dependencies(_run):
    """Print the detected source-files and dependencies."""
    pass


def save_config(_config, _log, config_filename="config.json"):
    """
    Store the updated configuration in a file.

    By default uses the filename "config.json", but that can be changed by
    setting the config_filename config entry.
    """
    pass


def _iterate_marked(cfg, config_mods):
    pass


def _format_entry(indent, entry):
    pass


def _format_config(cfg, config_mods):
    pass
