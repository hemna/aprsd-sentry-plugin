#!/usr/bin/env python

"""Tests for `aprsd_sentry_plugin` package."""


def test_module_imports():
    """The plugin module must import against the installed aprsd API."""
    import aprsd_sentry_plugin.sentry  # noqa: F401


def test_filter_does_not_claim_the_packet():
    """filter() must return None.

    aprsd treats any non-None return from a plugin's filter() as "handled"
    (PluginManager.run), and that suppresses the "Unknown command!" reply
    for messages addressed to the station.
    """
    from aprsd_sentry_plugin.sentry import SentryPlugin

    assert SentryPlugin.filter(None, packet=None) is None
