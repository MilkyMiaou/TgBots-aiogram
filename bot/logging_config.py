import structlog

def get_structlog_config(logs):
    return {
        "wraper_class": structlog.make_filtering_bound_logger(logs)
    }