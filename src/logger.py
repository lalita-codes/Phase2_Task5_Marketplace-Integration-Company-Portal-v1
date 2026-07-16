"""
Logger Configuration

This module configures logging for the Task 5 Marketplace Integration System.

Logs are written to:
- Console for live execution monitoring
- execution.log file for submission evidence
"""

import logging
import os
import yaml


def setup_logger():
    """
    Configure and return the application logger.
    """

    try:
        # Load configuration
        with open("config/config.yaml", "r") as file:
            config = yaml.safe_load(file)

        log_file = config["logging"]["log_file"]
        log_level = config["logging"]["log_level"]

        # Create logs directory if it doesn't exist
        os.makedirs(os.path.dirname(log_file), exist_ok=True)

        # Logger name Marketplace Integration System
        logger = logging.getLogger("Marketplace Integration System")
  
        # Prevent duplicate handlers
        if logger.hasHandlers():
            return logger

        logger.setLevel(getattr(logging, log_level.upper()))

        # File handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(getattr(logging, log_level.upper()))

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, log_level.upper()))

        # Log format
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger

    except FileNotFoundError:
        raise FileNotFoundError(
            "Configuration file 'config/config.yaml' not found."
        )

    except KeyError as e:
        raise KeyError(
            f"Missing configuration key: {e}"
        )

    except yaml.YAMLError as e:
        raise ValueError(
            f"Invalid YAML configuration: {e}"
        )

    except Exception as e:
        # Handle unexpected logger configuration errors
        raise Exception(
        f"Logger setup failed: {e}"
        )
        