import importlib
import pkgutil


def load_plugin_filters():
    '''
    Discover and load filter plugins from the stream_sifter namespace package.
    Returns a dict of {module_name: filter classes/functions}
    '''
    plugins = {}
    package = 'stream_sifter.plugins'
    for finder, name, ispkg in pkgutil.iter_modules():
        if name.startswith('stream_sifter_plugin_'):
            try:
                mod = importlib.import_module(name)
                plugin_filters = getattr(mod, 'filter_definitions', None)
                if plugin_filters:
                    plugins[name] = plugin_filters
            except Exception:
                continue
    return plugins
