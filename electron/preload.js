const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('desktop', {
  platform: 'windows',
  saveFile: (name, buf) => ipcRenderer.invoke('save-file', name, buf),
  autoBackup: json => ipcRenderer.invoke('auto-backup', json),
  openBackups: () => ipcRenderer.invoke('open-backups')
});
