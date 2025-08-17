#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup  # pylint: disable=import-error
from setuptools import find_packages

setup(name="automatic-train",
		version="0.0.1",
		description="",
		packages=find_packages(),
		install_requires=[
            "numpy>=2.3.2, < 3.0.0",
            "matplotlib>=3.10.5, < 4.0.0",
            "pytest>=8.4.1, < 9.0.0",
		],
		entry_points={
		},
		classifiers=[
				"Development Status :: 3 - Alpha",
				"Intended Audience :: Developers",
				"Operating System :: POSIX",
				"Programming Language :: Python :: 3.12.3",
		],
		)

# vim: tabstop=4 shiftwidth=4
