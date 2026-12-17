import logging
import os
import sys
from logging.handlers import RotatingFileHandler

from logger.logger_config import LoggerConfig


class Logger:
    if not os.path.isdir(LoggerConfig.LOGS_DIR_NAME):
        os.makedirs(LoggerConfig.LOGS_DIR_NAME)
    __logger = logging.getLogger(LoggerConfig.LOGGER_NAME)
    __logger.setLevel(LoggerConfig.LOGS_LEVEL)
    __handler_file = RotatingFileHandler(
        LoggerConfig.LOGS_FILE_NAME,
        maxBytes=LoggerConfig.MAX_BYTES,
        backupCount=LoggerConfig.BACKUP_COUNT,
    )
    __handler_stdout = logging.StreamHandler(sys.stdout)
    __formatter = logging.Formatter(LoggerConfig.FORMAT)
    __handler_file.setFormatter(__formatter)
    __handler_stdout.setFormatter(__formatter)
    __logger.addHandler(__handler_file)
    __logger.addHandler(__handler_stdout)

    @staticmethod
    def set_level(level: str | int) -> None:
        Logger.__logger.setLevel(level)

    @staticmethod
    def info(msg: str) -> None:
        Logger.__logger.info(msg)

    @staticmethod
    def debug(msg: str) -> None:
        Logger.__logger.debug(msg)

    @staticmethod
    def warning(msg: str) -> None:
        Logger.__logger.warning(msg)

    @staticmethod
    def error(msg: str) -> None:
        Logger.__logger.error(msg)

    @staticmethod
    def fatal(msg: str) -> None:
        Logger.__logger.fatal(msg=msg)

    @staticmethod
    def step(msg: str) -> None:
        Logger.__logger.info(msg=msg)
