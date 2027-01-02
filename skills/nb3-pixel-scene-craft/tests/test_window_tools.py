import os
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import window_tools as w  # noqa: E402


def art(seed=1, wid=384, hei=216):
    """blocks of a few art pixels, like a painted picture"""
    r = np.random.RandomState(seed)
    a = np.zeros((hei, wid, 3), "u1") + 120
    for _ in range(900):
        y, x = r.randint(0, hei), r.randint(0, wid)
        a[y:y + r.randint(1, 9), x:x + r.randint(1, 9)] = r.randint(30, 225, 3)
    return a


class WindowTools(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def p(self, n):
        return os.path.join(self.d, n)

    def save(self, n, a, size=None):
        im = Image.fromarray(a)
        (im.resize(size, 0) if size else im).save(self.p(n))
        return self.p(n)

    def test_right_grid_is_found_and_comes_back_exactly(self):
        a = art()
        f = self.save("a.png", a, (2720, 1530))
        self.assertEqual(w.main(["grid", f]), 0)
        g, c = w.to_grid(w.rgb(f))
        self.assertTrue((g == a).all())
        self.assertLess((c > .07).mean(), .01)

    def test_other_grids_are_refused(self):
        for n in (256, 512):
            f = self.save(f"b{n}.png", art(2, n, n * 9 // 16), (2720, 1530))
            self.assertEqual(w.main(["grid", f]), 1)

    def test_take_only_in_the_mask_and_cut_things_are_reported(self):
        scene = np.zeros((300, 500, 3), "u1") + 150
        scene[:, ::7] = 120
        scene[::9] = 100
        s = self.save("s.png", scene)
        ans = scene[20:236, 40:424].copy()
        ans[60:100, 100:140] = (200, 60, 40)          # the painted thing
        f = self.save("ans.png", ans, (2720, 1530))
        m = np.zeros((300, 500), "u1")
        m[70:150, 130:200] = 255
        self.assertEqual(w.main(["take", "--scene", s, "--at", "40,20", "--answer", f, "--mask", self.save("m.png", m), "--out", self.p("o.png"), "--layer", self.p("l.png")]), 0)
        o = w.rgb(self.p("o.png"))
        self.assertTrue((o[80:120, 140:180] == (200, 60, 40)).all())
        same = np.ones((300, 500), bool)
        same[80:120, 140:180] = False
        self.assertTrue((o[same] == scene[same]).all())
        self.assertEqual((np.asarray(Image.open(self.p("l.png")))[..., 3] > 0).sum(), 1600)
        m[:90] = 0                                     # ten rows too low
        self.assertEqual(w.main(["take", "--scene", s, "--at", "40,20", "--answer", f, "--mask", self.save("m2.png", m), "--out", self.p("o2.png")]), 1)

    def test_boards_lie_on_the_ground(self):
        for pattern in ("herringbone", "rising", "falling"):
            a = w.boards((216, 384), pattern=pattern)
            line = (a == (170, 112, 68)).all(-1)
            self.assertLess(a[..., 0].mean(0).std(), 6, pattern)          # no upright stripes of one tone
            self.assertTrue(.08 < line.mean() < .5, (pattern, line.mean()))
            # two squares sideways and one up or down stays on a joint far more often than two squares straight up
            up = (line[1:, :-2] & line[:-1, 2:]).sum() / line.sum()
            down = (line[:-1, :-2] & line[1:, 2:]).sum() / line.sum()
            stand = (line[:-2] & line[2:]).sum() / line.sum()
            if pattern != "falling":
                self.assertGreater(up, stand + .2)
            if pattern != "rising":
                self.assertGreater(down, stand + .2)

    def test_boards_only_in_the_mask_and_windows_fit(self):
        pic = self.save("flat.png", np.zeros((216, 384, 3), "u1") + 90)
        m = np.zeros((216, 384), "u1")
        m[50:150, 60:300] = 255
        f = self.save("floor.png", m)
        self.assertEqual(w.main(["boards", "--picture", pic, "--mask", f, "--out", self.p("laid.png")]), 0)
        a = w.rgb(self.p("laid.png"))
        self.assertTrue((a[m == 0] == 90).all())
        self.assertFalse((a[m > 0] == 90).all(-1).any())
        whole = w.boards((216, 384))                      # the same floor seen through a window further right and down
        part = w.boards((100, 200), at=(-40, -30))
        self.assertTrue((whole[30:130, 40:240] == part).all())
        with self.assertRaises(SystemExit):
            w.main(["boards", "--picture", pic, "--mask", f, "--out", pic])

    def test_card_and_beside(self):
        s = self.save("s.png", art(3, 500, 300))
        self.assertEqual(w.main(["card", "--picture", s, "--at", "50,40", "--out", self.p("c.png")]), 0)
        self.assertEqual(Image.open(self.p("c.png")).size, (2688, 1512))
        z = np.zeros((64, 64, 4), "u1")
        z[4:61, 20:44] = 255
        self.assertEqual(w.main(["beside", "--picture", s, "--figure", self.save("f.png", z), "--at", "200,200", "--out", self.p("b.png")]), 0)


if __name__ == "__main__":
    unittest.main()
