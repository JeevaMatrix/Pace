"""
The one-line switch. Everything else in the app calls
get_llm_provider() and never imports Ollama, Azure, or Gemini directly.

    LLM_PROVIDER=ollama         (default — free, local, needs models
                                 actually downloaded, which is what's
                                 currently blocked on your network)
    LLM_PROVIDER=gemini         (free tier, cloud — worth trying since
                                 it's a different vendor than Ollama;
                                 needs a free API key, see gemini_provider.py)
    LLM_PROVIDER=azure_openai   (production — needs credentials from Mindsprint)
"""

import os

_provider_instance = None


def get_llm_provider():
    global _provider_instance
    if _provider_instance is not None:
        return _provider_instance

    # Read fresh here, not as a module-level constant. A module-level
    # `os.getenv()` gets evaluated once, the first time this file is
    # imported — and if that happens to occur before config/settings.py's
    # load_dotenv() has run (easy to trigger by accident through a long
    # import chain: main.py -> routes -> ... -> this file), it silently
    # locks to the "ollama" default forever for that process, regardless
    # of what .env actually says. Reading it inside the function instead
    # means it's evaluated the first time a request actually needs a
    # provider — well after startup — so load order can't break it.
    llm_provider = os.getenv("LLM_PROVIDER", "ollama")

    if llm_provider == "azure_openai":
        from llm.azure_openai_provider import AzureOpenAIProvider
        _provider_instance = AzureOpenAIProvider()
    elif llm_provider == "gemini":
        from llm.gemini_provider import GeminiProvider
        _provider_instance = GeminiProvider()
    else:
        from llm.ollama_provider import OllamaProvider
        _provider_instance = OllamaProvider()

    return _provider_instance
