// Company Books - Windows app. Your data is stored on this computer (in the app's data folder),
// and a backup file is written every day to Documents\Company Books\Auto backups.
const { app, BrowserWindow, ipcMain, dialog, shell } = require('electron');
const path = require('path');
const fs = require('fs');

if (!app.requestSingleInstanceLock()) { app.quit(); }
let win;
const backupDir = () => path.join(app.getPath('documents'), 'Company Books', 'Auto backups');

function createWindow() {
  win = new BrowserWindow({
    width: 1360, height: 900, minWidth: 380, minHeight: 560,
    backgroundColor: '#1b1b1b', title: 'Company Books',
    icon: path.join(__dirname, 'icon.png'),
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, nodeIntegration: false, spellcheck: true }
  });
  win.removeMenu();
  win.loadFile(path.join(__dirname, '..', 'www', 'index.html'));
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:\/\//.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith('file:')) { e.preventDefault(); if (/^https?:\/\//.test(url)) shell.openExternal(url); } });
  win.webContents.on('before-input-event', (e, input) => { if (input.type === 'keyDown' && input.key === 'F12') win.webContents.toggleDevTools(); });
}

ipcMain.handle('save-file', async (e, name, buf) => {
  const r = await dialog.showSaveDialog(win, { defaultPath: path.join(app.getPath('documents'), String(name).replace(/[\\/:*?"<>|]+/g, '_')) });
  if (r.canceled || !r.filePath) return false;
  fs.writeFileSync(r.filePath, Buffer.from(buf));
  return r.filePath;
});
ipcMain.handle('auto-backup', async (e, json) => {
  const dir = backupDir(); fs.mkdirSync(dir, { recursive: true });
  const d = new Date(); const day = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const f = path.join(dir, 'books-' + day + '.json'); fs.writeFileSync(f, json);
  const files = fs.readdirSync(dir).filter(x => /^books-\d{4}-\d\d-\d\d\.json$/.test(x)).sort();
  while (files.length > 30) fs.unlinkSync(path.join(dir, files.shift()));
  return f;
});
ipcMain.handle('open-backups', async () => { fs.mkdirSync(backupDir(), { recursive: true }); return shell.openPath(backupDir()); });

app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.whenReady().then(createWindow);
app.on('window-all-closed', () => app.quit());
