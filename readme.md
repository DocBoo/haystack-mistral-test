
This project is a test of HayStack with Mistral.
To check your Mistral usage, go to https://console.mistral.ai/usage.

# Prepare environment

```
$ python3 -m venv .venv
$ source .venv/bin/activate
```

## Set Mistral API Key, replace "xx" with you Mistral API Key.

You can check your API Key here: https://console.mistral.ai/api-keys
You can check your quota here: https://console.mistral.ai/workspace/limits

```
(.venv) $ echo 'export MISTRAL_API_KEY="xx"' >> ~/.venv
```
## Reload the environment 
```
(.venv) $ source ~/.venv
```

# Install with requirements file

```
(.venv) $ pip install -r requirements.txt
```

# Fresh install

```
(.venv) $ pip install mistral-haystack

(.venv) $ pip freeze > requirements.txt
```

## Run

```
(.venv) $ python 01_Simple.py
(.venv) $ python 02_SimpleStreaming.py
(.venv) $ python 03_DocumentEmbedder.py
(.venv) $ python 04_TextEmbedder.py
```


# End
```
(.venv) $ deactivate
$ rm -rf .venv
```
