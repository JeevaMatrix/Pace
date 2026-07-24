"""
==========================================================
File : provider_factory.py

Purpose:
Enterprise Provider Factory.

Responsible for creating the configured
Project Management provider.

PACE never directly creates PlaneProvider,
JiraProvider or AzureProvider.

--------------------------------------------------------
MODIFIED (production cleanup pass):
Jira is the company's real PM tool and is now the
primary/default provider (PM_PROVIDER=jira).

Plane was only ever a demo stand-in used to show the
pipeline working without needing Jira credentials.
Its provider class and import are kept below, commented
out, so it can be re-enabled quickly for a demo by
uncommenting the import + registry line + setting
PM_PROVIDER=plane in .env. It is NOT deleted, just
disabled, since it may still be useful for showing a
live end-to-end run before real Jira credentials exist.
--------------------------------------------------------

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from config.settings import PM_PROVIDER

from integrations.project_management.jira_provider import (
    JiraProvider
)

# --------------------------------------------------------
# MODIFIED (plan update): Plane is the active DEMO provider
# again — no Jira credentials/instance available yet for a
# live demo. Jira stays fully wired below (commented registry
# line only) so switching to production is a one-line flip:
# uncomment the "jira" line below, set PM_PROVIDER=jira,
# add real JIRA_* values to .env.
# --------------------------------------------------------
from integrations.project_management.plane_provider import (
    PlaneProvider
)

# Future Providers (not started, kept as scaffolding)
'''from integrations.project_management.azure_provider import (
    AzureProvider
)'''

'''from integrations.project_management.github_provider import (
    GithubProvider
)'''


# --------------------------------------------------------
# Provider Factory
# --------------------------------------------------------

class ProviderFactory:

    """
    Factory responsible for creating
    Project Management providers.
    """

    _providers = {

        "plane": PlaneProvider,   # ACTIVE for demo

        # "jira": JiraProvider,   # uncomment + set PM_PROVIDER=jira for production

        #"azure": AzureProvider,

        #"github": GithubProvider

    }

    # --------------------------------------------------

    @classmethod
    def register_provider(

        cls,

        name,

        provider_class

    ):

        """
        Register a new provider at runtime.
        """

        cls._providers[name.lower()] = provider_class

    # --------------------------------------------------

    @classmethod
    def get_provider(

        cls,

        provider_name=None

    ):

        """
        Returns the requested provider.

        If provider_name is None,
        the provider configured in
        settings.py is returned.
        """

        if provider_name is None:

            provider_name = PM_PROVIDER

        provider_name = provider_name.lower()

        if provider_name not in cls._providers:

            supported = ", ".join(

                cls._providers.keys()

            )

            raise ValueError(

                f"Unsupported Provider '{provider_name}'. "

                f"Supported Providers: {supported}"

            )

        return cls._providers[provider_name]()


# --------------------------------------------------------
# Backward Compatibility
# --------------------------------------------------------

def get_pm_provider():

    """
    Legacy wrapper.

    Existing code using
    get_pm_provider()
    continues to work.
    """

    return ProviderFactory.get_provider()