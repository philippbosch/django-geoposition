from __future__ import unicode_literals


try:
    from south.modelsinspector import add_introspection_rules   # type: ignore
    add_introspection_rules([], ["^geoposition\.fields\.GeopositionField"])
except ImportError:
    pass
