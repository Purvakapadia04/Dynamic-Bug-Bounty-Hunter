import requests
import subprocess
import os


# ----------------------------------------
# SQL Injection Scanner
# ----------------------------------------

def scan_sql(target):

    payload = "' OR '1'='1"

    try:

        response = requests.post(

            target + "/login",

            data={

                "username": payload,

                "password": "test"

            },

            timeout=10

        )

        if "SQL Injection" in response.text:

            return {

                "risk": "High",

                "result": "SQL Injection vulnerability detected."

            }

        return {

            "risk": "Low",

            "result": "SQL Injection not detected."

        }

    except Exception as e:

        return {

            "risk": "Unknown",

            "result": str(e)

        }


# ----------------------------------------
# XSS Scanner
# ----------------------------------------

def scan_xss(target):

    payload = "<script>alert(1)</script>"

    try:

        response = requests.get(

            target + "/search",

            params={

                "q": payload

            },

            timeout=10

        )

        if payload in response.text:

            return {

                "risk": "High",

                "result": "Reflected XSS detected."

            }

        return {

            "risk": "Low",

            "result": "XSS not detected."

        }

    except Exception as e:

        return {

            "risk": "Unknown",

            "result": str(e)

        }


# ----------------------------------------
# Command Injection Scanner
# ----------------------------------------

def scan_command(target):

    payload = "127.0.0.1 && whoami"

    try:

        response = requests.get(

            target + "/ping",

            params={

                "host": payload

            },

            timeout=10

        )

        if "command" in response.text.lower():

            return {

                "risk": "High",

                "result": "Possible Command Injection."

            }

        return {

            "risk": "Low",

            "result": "Command Injection not detected."

        }

    except Exception as e:

        return {

            "risk": "Unknown",

            "result": str(e)

        }


# ----------------------------------------
# SSRF Scanner
# ----------------------------------------

def scan_ssrf(target):

    try:

        response = requests.get(

            target + "/fetch",

            params={

                "url": "http://127.0.0.1"

            },

            timeout=10

        )

        return {

            "risk": "Medium",

            "result": response.text[:200]

        }

    except Exception as e:

        return {

            "risk": "Unknown",

            "result": str(e)

        }


# ----------------------------------------
# Directory Traversal Scanner
# ----------------------------------------

def scan_directory(target):

    payload = "../../../../secret.txt"

    try:

        response = requests.get(

            target + "/read",

            params={

                "path": payload

            },

            timeout=10

        )

        if "secret" in response.text.lower():

            return {

                "risk": "High",

                "result": "Directory Traversal vulnerability detected."

            }

        return {

            "risk": "Low",

            "result": "Directory Traversal not detected."

        }

    except Exception as e:

        return {

            "risk": "Unknown",

            "result": str(e)

        }