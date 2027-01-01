import json
import os
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import scene_tools as t  # noqa: E402


class SceneTools(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.depth = np.full((160, 200), -1000.)

    def p(self, n):
        return os.path.join(self.d, n)

    def test_nobody_is_hidden_by_what_stands_behind(self):
        self.depth[40:120, 60:140] = 90
        crumbs, seen = t.audit(self.depth, [100], [130], [130.])
        self.assertEqual((crumbs.sum(), seen[0]), (0, 1))

    def test_a_wall_in_front_hides_cleanly(self):
        self.depth[90:150, :] = 150
        crumbs, seen = t.audit(self.depth, [100], [120], [120.])
        self.assertEqual(crumbs.sum(), 0)
        self.assertTrue(.3 < seen[0] < .7)

    def test_a_hole_in_the_wall_is_a_crumb(self):
        self.depth[60:150, :] = 150
        self.depth[100:102, 100:102] = -1000
        crumbs, _ = t.audit(self.depth, [100], [120], [120.])
        self.assertEqual(sorted(zip(*np.nonzero(crumbs))), [(100, 100), (100, 101), (101, 100), (101, 101)])

    def test_who_is_gone_is_counted(self):
        self.depth[:, :] = 150
        _, seen = t.audit(self.depth, [100], [120], [120.])
        self.assertEqual(seen[0], 0)

    def test_colours_survive_the_way_there_and_back(self):
        a = np.random.RandomState(1).randint(0, 256, (300, 3)).astype("u1")
        self.assertLessEqual(np.abs(t.rgb(t.lab(a)).astype(int) - a).max(), 1)

    def test_light(self):
        day = np.zeros((80, 120, 3), "u1") + np.array([90, 140, 60], "u1")
        day[:20] = day[60:64, 50:54] = 245, 237, 218
        night = t.light(day, "night", [[60, 40, 30, 1.]], day[0, 0], (28, 39, 64))
        self.assertTrue((night[0, 0] == (28, 39, 64)).all() and (night[61, 51] == (28, 39, 64)).all())  # sky between the branches too
        self.assertGreater(int(night[40, 60].sum()), int(night[40, 5].sum()) + 60)
        self.assertEqual(len(np.unique(night[25:55, 0:20].reshape(-1, 3), axis=0)), 1)                   # equal stays equal
        lit = np.zeros((80, 120), bool)
        lit[40, 60] = True
        self.assertTrue((t.light(day, "night", lit=lit)[40, 60] == day[40, 60]).all())
        dusk = t.light(day, "sunset")
        self.assertTrue(night[40, 5].sum() < dusk[40, 5].sum() < day[40, 5].sum())

    def test_command_line(self):
        Image.fromarray(np.zeros((160, 200, 3), "u1") + 99).save(self.p("a.png"))
        np.save(self.p("d.npy"), self.depth)
        np.savez(self.p("w.npz"), x=np.array([50, 100]), y=np.array([120, 130]), s=np.array([120., 130.]))
        self.assertEqual(t.main(["audit", "--picture", self.p("a.png"), "--depth", self.p("d.npy"), "--walk", self.p("w.npz"), "--out", self.p("o.png")]), 0)
        json.dump([[60, 60, 30, 1]], open(self.p("l.json"), "w"))
        self.assertEqual(t.main(["light", "--mood", "night", "--picture", self.p("a.png"), "--lamps", self.p("l.json"), "--out", self.p("n.png")]), 0)
        with self.assertRaises(SystemExit):
            t.main(["light", "--mood", "night", "--picture", self.p("a.png"), "--out", self.p("a.png")])


if __name__ == "__main__":
    unittest.main()
