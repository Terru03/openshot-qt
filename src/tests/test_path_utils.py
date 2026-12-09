"""
 @file
 @brief Unit tests for local path normalization helpers
"""

import os
import sys
import tempfile
import unittest


PATH = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if PATH not in sys.path:
    sys.path.append(PATH)

from classes.path_utils import (
    absolute_media_path, absolute_path_from_export, comparable_local_path, normalized_local_path,
)


class PathUtilsTests(unittest.TestCase):
    def test_windows_drive_paths_are_treated_as_local_paths(self):
        path = r"C:\Projects\example_assets\title\intro.svg"

        self.assertEqual(normalized_local_path(path), os.path.normpath(os.path.abspath(path)))
        self.assertEqual(comparable_local_path(path), os.path.normcase(os.path.normpath(os.path.abspath(path))))

    def test_content_uris_remain_opaque(self):
        path = "content://documents/tree/project.osp"

        self.assertEqual(normalized_local_path(path), path)
        self.assertEqual(comparable_local_path(path), path)

    def test_project_tokens_require_a_complete_path_component(self):
        with tempfile.TemporaryDirectory() as root:
            project = os.path.join(root, "project", "edit.osp")
            export = os.path.join(root, "export")
            for name in ("@assets-logo.svg", "@emojis.mov", "@transitions-final.mp4", "@colorspace.png"):
                with self.subTest(name=name):
                    self.assertEqual(absolute_media_path(name, project), os.path.join(root, "project", name))
                    self.assertEqual(absolute_path_from_export(name, export, project), os.path.join(export, name))

            asset = os.path.join(root, "project", "edit_assets", "title", "logo.svg")
            self.assertEqual(absolute_media_path(r"@assets\title\logo.svg", project), asset)
            self.assertEqual(absolute_path_from_export("@assets/title/logo.svg", export, project), asset)
