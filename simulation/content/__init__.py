"""
Simulation content: institution data, curriculum and course outlines.

load() imports every outline module and returns the COURSES dict keyed by
course code (see _dsl.course for the shape).
"""
import importlib

OUTLINE_MODULES = [
    'outlines_sem1', 'outlines_sem2', 'outlines_labs1', 'outlines_labs2',
    'outlines_maths_hum', 'outlines_cs_core', 'outlines_cs_upper', 'outlines_cs_electives',
    'outlines_ai', 'outlines_ai_upper', 'outlines_se', 'outlines_se_upper', 'outlines_fyp',
]


def load(only_existing=False):
    from ._dsl import COURSES
    for name in OUTLINE_MODULES:
        try:
            importlib.import_module(f'{__name__}.{name}')
        except ModuleNotFoundError as e:
            if only_existing and name in str(e):
                continue
            raise
    return COURSES
