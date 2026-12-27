"""python3 -m unittest discover -s tests      no key, no network, no Blender: loops, the pixel grid, a card there and back, the checks"""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SAMPLE = lambda n: os.path.join(ROOT, 'samples', n)
read = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(int)


def run(script, *a):
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', script), *map(str, a)], capture_output=True, text=True, env={**os.environ, 'PVKIT': os.path.join(ROOT, 'kit')})
    return r.returncode, r.stdout + r.stderr


class Props(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.d = self.t.name
        self.at = lambda *n: os.path.join(self.d, *n)

    def tearDown(self):
        self.t.cleanup()

    def hard(self, a):
        self.assertTrue(set(np.unique(a[..., 3])) <= {0, 255}, 'half-clear pixels')
        self.assertFalse(a[a[..., 3] == 0].any(), 'clear pixels have a colour')

    def test_painted_poses_become_a_loop(self):
        code, out = run('starter_animal.py', 'cells', SAMPLE('duck_sheet.png'), self.at('f'), 'duck', '--row', 0, '--width', 200, '--stand', '--fps', 6)
        self.assertEqual(code, 0, out)
        F = [read(self.at('f', 'duck_%d.png' % i)) for i in range(4)]
        self.assertEqual(len({f.shape for f in F}), 1)
        for f in F:
            self.hard(f)
            self.assertTrue(26 <= f.shape[0] <= 34 and 28 <= f.shape[1] <= 38, f.shape)
        self.assertEqual(len({np.nonzero(f[..., 3])[0].max() for f in F}), 1, 'the feet leave their row')
        self.assertLessEqual(len({tuple(p) for f in F for p in f[f[..., 3] > 0][:, :3]}), 48, 'the frames do not share their tones')
        code, out = run('check_sprite.py', '--loop', *[self.at('f', 'duck_%d.png' % i) for i in range(4)], '--foot')
        self.assertEqual(code, 0, out)

    def test_one_drawing_swims_without_new_colours(self):
        code, out = run('starter_animal.py', 'bend', SAMPLE('koi.png'), self.at('f'), 'koi', '--head', 'left', '--frames', 16, '--amp', 3, '--fps', 12)
        self.assertEqual(code, 0, out)
        k = read(SAMPLE('koi.png')); tones = {tuple(p) for p in k[k[..., 3] > 0][:, :3]}
        seen = set()
        for i in range(16):
            f = read(self.at('f', 'koi_%d.png' % i)); self.hard(f)
            self.assertTrue({tuple(p) for p in f[f[..., 3] > 0][:, :3]} <= tones, 'a new colour')
            seen.add(f.tobytes())
        self.assertGreater(len(seen), 6)

    def test_grid_of_the_painter_is_found(self):
        code, out = run('prop_tool.py', 'grid', SAMPLE('duck_sheet.png'))
        self.assertEqual(code, 0, out)

    def test_a_card_is_the_answer_to_itself(self):
        for i, n in enumerate(('upright', 'level')):                      # two small things, 1:1
            a = read(SAMPLE('koi.png')).astype('u1')
            Image.fromarray(a if i else np.rot90(a).copy()).save(self.at(n + '.png'))
        code, out = run('prop_tool.py', 'card', self.at('card.png'), self.at('upright.png'), self.at('level.png'), '--things', 'a koi seen from above, head down; the same koi, head to the left')
        self.assertEqual(code, 0, out)
        self.assertIn('magenta', Path(self.at('card.txt')).read_text(encoding='utf8').lower())
        code, out = run('prop_tool.py', 'sheet', self.at('card.png'), self.at('back'), '--layout', self.at('card.json'))
        self.assertEqual(code, 0, out)
        for n in ('upright', 'level'):
            a, b = read(self.at(n + '.png')), read(self.at('back', n + '.png'))
            v = np.nonzero(a[..., 3]); w = np.nonzero(b[..., 3])
            size = lambda q: (q[0].max() - q[0].min(), q[1].max() - q[1].min())
            self.assertEqual(size(v), size(w), n)
            self.assertEqual(len(v[0]), len(w[0]), n + ' lost or won pixels')

    def test_a_stretched_answer_keeps_its_places(self):
        """some tools give 2752 x 1536 for 16:9, a little wider than the card. Things at the lower edge must not move"""
        r = np.random.RandomState(3); names = []
        for i in range(16):                                               # small chequered boxes, four rows down to the lower edge
            a = np.zeros((50, 90, 4), 'u1'); a[..., 3] = 255
            a[..., :3] = np.kron(r.randint(60, 200, (10, 18, 3)), np.ones((5, 5, 1)))
            a[..., 1] = np.maximum(a[..., 1], 90)
            names.append('box_%d' % i); Image.fromarray(a).save(self.at(names[-1] + '.png'))
        code, out = run('prop_tool.py', 'card', self.at('card.png'), *[self.at(n + '.png') for n in names])
        self.assertEqual(code, 0, out)
        Image.open(self.at('card.png')).resize((2752, 1536), Image.BICUBIC).save(self.at('answer.jpg'), quality=92)
        code, out = run('prop_tool.py', 'sheet', self.at('answer.jpg'), self.at('back'), '--layout', self.at('card.json'))
        self.assertEqual(code, 0, out)
        P = json.loads(Path(self.at('back', 'props.json')).read_text(encoding='utf8'))
        for n in names:
            self.assertEqual((P[n]['moved'], P[n]['w'], P[n]['h']), ([0, 0], 90, 50), n + '\n' + out)

    def test_the_check_finds_a_bad_sprite(self):
        a = read(SAMPLE('koi.png')).astype('u1'); a[a[..., 3] > 0, 3] = 255
        Image.fromarray(a).resize((90, 40), Image.BILINEAR).save(self.at('soft.png'))
        code, out = run('check_sprite.py', self.at('soft.png'))
        self.assertNotEqual(code, 0, out)


if __name__ == '__main__':
    unittest.main()
