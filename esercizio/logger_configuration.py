import logging


def init_logger():
    logging.getLogger().handlers.clear()

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    #FILE hANDLER CONFIG
    fh = logging.FileHandler("output_log.log", 'w+')
    logger.addHandler(fh)
    formatter = logging.Formatter(
        fmt="%(asctime)s - %(threadName)s - %(thread)s - %(levelname)s - %(name)s - %(lineno)d - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    fh.setFormatter(formatter)

    #JSON HANDLER
    file_handler=logging.FileHandler("output_log.json", 'w+')
    logger.addHandler(file_handler)
    file_formatter=logging.Formatter(
        '''{ "time":"%(asctime)s", "name": "%(name)s", "level": "%(levelname)s", "message": "%(message)s", "thread_name": "%(threadName)s", "thread_id": %(thread)s}''',
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(file_formatter)
    return logger
