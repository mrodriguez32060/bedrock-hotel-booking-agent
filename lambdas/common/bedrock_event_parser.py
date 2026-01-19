def extract_parameters(event):
    """
    Normalizes Bedrock Agent action group event parameters.

    Expected Bedrock format:
    {
      "parameters": [
        {"name": "paramName", "value": "paramValue"}
      ]
    }

    Returns:
      dict of parameter name -> value
    """

    params = {}

    if not event or "parameters" not in event:
        return params

    for item in event.get("parameters", []):
        name = item.get("name")
        value = item.get("value")
        if name:
            params[name] = value

    return params
