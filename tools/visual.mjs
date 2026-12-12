import { PNG } from "pngjs";
import fs from "node:fs";
export function compare(a, b, ids, file) {
  const w = Math.max(a.png.width, b.png.width),
    h = Math.max(a.png.height, b.png.height);
  const diff = new PNG({ width: w, height: h }),
    mask = new Uint8Array(w * h);
  let changed = 0;
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) {
      const i = y * w + x;
      if (
        [a.png, b.png].some((p) => x >= p.width || y >= p.height) ||
        [0, 1, 2, 3].some(
          (c) =>
            Math.abs(
              a.png.data[(y * a.png.width + x) * 4 + c] -
                b.png.data[(y * b.png.width + x) * 4 + c],
            ) > 12,
        )
      ) {
        mask[i] = 1;
        changed++;
        diff.data[i * 4] = 255;
        diff.data[i * 4 + 3] = 255;
      }
    }
  const write = (name, p) =>
    fs.writeFileSync(file(name + ".png"), PNG.sync.write(p));
  write("diff", diff);
  const items = ids.map((id) => {
    const n = a.nodes[id],
      m = b.nodes[id];
    if (!m || m.tag !== n.tag) return { id, missing: true };
    const geometry = Math.max(
      ...["x", "y", "w", "h"].map((k) => Math.abs(n[k] - m[k])),
    );
    const styles = Object.keys(n.style).filter(
      (k) => n.style[k] !== m.style[k],
    );
    const x = Math.max(0, Math.floor(n.x)),
      y = Math.max(0, Math.floor(n.y)),
      width = Math.min(a.png.width, b.png.width, Math.ceil(n.x + n.w)) - x,
      height = Math.min(a.png.height, b.png.height, Math.ceil(n.y + n.h)) - y;
    let pixels = 0;
    if (n.visible && width > 0 && height > 0) {
      for (let j = y; j < y + height; j++)
        for (let i = x; i < x + width; i++) pixels += mask[j * w + i];
      for (const [name, p] of [
        ["source", a.png],
        ["candidate", b.png],
      ]) {
        const crop = new PNG({ width, height });
        PNG.bitblt(p, crop, x, y, width, height, 0, 0);
        write(name + "-region-" + id, crop);
      }
    }
    return { id, geometry, styles, pixels, textEqual: n.text === m.text };
  });
  return { changed, fraction: changed / (w * h), items };
}
