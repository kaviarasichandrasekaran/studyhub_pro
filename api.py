
import requests
import logging


def make_request(method, url, data=None, return_status=False):

    logging.info(f"Sending {method} request to {url}")

    try:
        response = requests.request(
            method,
            url,
            json=data,
            timeout=5
        )

        response.raise_for_status()

        logging.info(f"{method} request successful")

    except requests.exceptions.RequestException as error:

        logging.error(f"API request failed: {error}")
        raise

    if return_status:
        return response.status_code
    else:
        return response.json()
