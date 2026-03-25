# Pydantic v2 no longer uses ENCODERS_BY_TYPE for custom JSON encoding.
# Datetime serialization is handled via PlainSerializer in common/types.py.
# This module is kept as a no-op for backward compatibility with main.py imports.
