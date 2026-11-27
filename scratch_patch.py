import os

path = "/home/yashaswi_a_r/superset_env/lib/python3.11/site-packages/superset/extensions/metastore_cache.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

target = "default_timeout: int = 300,\n    ) -> None:"
replacement = "default_timeout: int = 300,\n        **kwargs: Any,\n    ) -> None:"
if target in content:
    content = content.replace(target, replacement)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Successfully patched metastore_cache.py")
else:
    print("Target string not found, checking if already patched")
