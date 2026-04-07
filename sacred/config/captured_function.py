#!/usr/bin/env python
# coding=utf-8

import time
from datetime import timedelta

import wrapt
from sacred.config.custom_containers import fallback_dict
from sacred.config.signature import Signature
from sacred.randomness import create_rnd, get_seed
from sacred.utils import ConfigError


def create_captured_function(function, prefix=None):
    pass


@wrapt.decorator
def captured_function(wrapped, instance, args, kwargs):
    pass
