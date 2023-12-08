# Running Pytests

The recommended way to run the tests, is to install the dependencies from the repo:

```python
python3 -m pip install -r requirements_tests.txt
```

**Optional:** Add test ROMs to `test_roms/secrets/` otherwise some tests will be skipped. But most test ROMs will be downloaded automatically, as they are released under permissive licenses. NO COMMERCIAL ROMS ARE DISTRIBUTED OR DOWNLOADED!

Now you can run pytests from the root of the Git repo:

```python
python3 -m pytest tests/ -n4 -v
```

Note: `-n4` and `-v` are optional. They make the tests run with 4 CPU cores and with verbose logging.