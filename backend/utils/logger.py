"""
==========================================================
File : logger.py

Purpose:
Provides a centralized logging utility for PACE.

Instead of using print() statements throughout
the project, every module should use this logger.

Benefits
--------
• Consistent log formatting
• Easier debugging
• File logging support
• Production ready
• Future integration with Azure Monitor,
  Splunk, ELK Stack, etc.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import logging

import os

from datetime import datetime


# --------------------------------------------------------
# Create Logs Folder
# --------------------------------------------------------

os.makedirs(

    "logs",

    exist_ok=True

)


# --------------------------------------------------------
# Log File Name
# --------------------------------------------------------

log_file = (

    f"logs/"

    f"pace_"

    f"{datetime.now().strftime('%Y%m%d')}.log"

)


# --------------------------------------------------------
# Configure Logger
# --------------------------------------------------------

logging.basicConfig(

    level=logging.INFO,

    format=(

        "%(asctime)s | "

        "%(levelname)s | "

        "%(name)s | "

        "%(message)s"

    ),

    handlers=[

        logging.FileHandler(log_file),

        logging.StreamHandler()

    ]

)


# --------------------------------------------------------
# Logger Factory
# --------------------------------------------------------

def get_logger(name):

    """
    Returns a logger for the requested module.

    Example
    -------

    logger = get_logger(__name__)

    logger.info("Meeting Processed")

    """

    return logging.getLogger(name)