// Stamp: JayLi·SHA1988
// Electron 真机走查截图：CDP page.screenshot 在本环境下会卡在 "fonts loaded" 之后
// （合成器/CDP 限制），改用 Electron 主进程 webContents.capturePage()，稳定可靠。
import { mkdir, writeFile } from 'node:fs/promises';
import { dirname } from 'node:path';

/**
 * 把 playwright Page 的 screenshot 替换为走 Electron capturePage 的实现。
 * patch 的是原型，因此主窗口与后续打开的设置/产物子窗口都会生效。
 */
export function patchElectronScreenshot(app, page) {
  const proto = Object.getPrototypeOf(page);
  const original = proto.screenshot;
  if (proto.__himCapturePatched) return;
  proto.__himCapturePatched = true;
  proto.screenshot = async function (opts = {}) {
    try {
      const title = await this.title();
      const b64 = await app.evaluate(async (wantedTitle) => {
        const { BrowserWindow } = require('electron');
        const wins = BrowserWindow.getAllWindows().filter((w) => !w.isDestroyed() && w.isVisible());
        const win = wins.find((w) => w.getTitle() === wantedTitle) || wins[0];
        if (!win) return null;
        const img = await win.webContents.capturePage();
        return img.toDataURL().split(',')[1];
      }, title);
      if (!b64) return original.call(this, opts);
      const buffer = Buffer.from(b64, 'base64');
      if (opts.path) {
        await mkdir(dirname(opts.path), { recursive: true });
        await writeFile(opts.path, buffer);
      }
      return buffer;
    } catch {
      return original.call(this, opts);
    }
  };
}
