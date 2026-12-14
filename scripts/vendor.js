// Copies the PDF, ZIP and PDF-reading libraries into www/vendor so the app works offline.
const fs = require('fs'), path = require('path');
const out = path.join(__dirname, '..', 'www', 'vendor'); fs.mkdirSync(out, { recursive: true });
const files = [
  ['jszip/dist/jszip.min.js', 'jszip.min.js'],
  ['jspdf/dist/jspdf.umd.min.js', 'jspdf.umd.min.js'],
  ['pdfjs-dist/build/pdf.min.js', 'pdf.min.js'],
  ['pdfjs-dist/build/pdf.worker.min.js', 'pdf.worker.min.js']
];
for (const [from, to] of files) { fs.copyFileSync(require.resolve(from), path.join(out, to)); console.log('vendor:', to); }
