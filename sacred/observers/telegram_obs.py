#!/usr/bin/env python
# coding=utf-8

from sacred.observers.base import RunObserver, td_format
from sacred.config.config_files import load_config_file
import logging


DEFAULT_TELEGRAM_PRIORITY = 10


class TelegramObserver(RunObserver):
    """Sends a message to Telegram upon completion/failing of an experiment."""

    @staticmethod
    def get_proxy_request(telegram_config):
        pass

    @classmethod
    def from_config(cls, filename):
        """
        Create a TelegramObserver from a given configuration file.

        The file can be in any format supported by Sacred
        (.json, .pickle, [.yaml]).
        It has to specify a ``token`` and a ``chat_id`` and can optionally set
        ``silent_completion``, ``started_text``, ``completed_text``,
        ``interrupted_text``, and ``failed_text``.
        """
        pass

    def __init__(
        self,
        bot,
        chat_id,
        silent_completion=False,
        priority=DEFAULT_TELEGRAM_PRIORITY,
        **kwargs,
    ):
        self.silent_completion = silent_completion
        self.chat_id = chat_id
        self.bot = bot

        self.started_text = (
            "♻ *{experiment[name]}* "
            "started at _{start_time}_ "
            "on host `{host_info[hostname]}`"
        )
        self.completed_text = (
            "✅ *{experiment[name]}* "
            "completed after _{elapsed_time}_ "
            "with result=`{result}`"
        )
        self.interrupted_text = (
            "⚠ *{experiment[name]}* " "interrupted after _{elapsed_time}_"
        )
        self.failed_text = (
            "❌ *{experiment[name]}* failed after "
            "_{elapsed_time}_ with `{error}`\n\n"
            "Backtrace:\n```{backtrace}```"
        )
        self.run = None
        self.priority = priority

    def started_event(
        self, ex_info, command, host_info, start_time, config, meta_info, _id
    ):
        pass

    def get_started_text(self):
        pass

    def get_completed_text(self):
        pass

    def get_interrupted_text(self):
        pass

    def get_failed_text(self):
        pass

    def completed_event(self, stop_time, result):
        pass

    def interrupted_event(self, interrupt_time, status):
        pass

    def failed_event(self, fail_time, fail_trace):
        pass
