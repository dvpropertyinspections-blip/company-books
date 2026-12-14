// Copies the PDF, ZIP and PDF-reading libraries and the fonts into www/vendor so the app works offline.
const fs = require('fs'), path = require('path');
const out = path.join(__dirname, '..', 'www', 'vendor'); fs.mkdirSync(out, { recursive: true });
const files = [
  ['jszip/dist/jszip.min.js', 'jszip.min.js'],
  ['jspdf/dist/jspdf.umd.min.js', 'jspdf.umd.min.js'],
  ['pdfjs-dist/build/pdf.min.js', 'pdf.min.js'],
  ['pdfjs-dist/build/pdf.worker.min.js', 'pdf.worker.min.js']
];
for (const [from, to] of files) { fs.copyFileSync(require.resolve(from), path.join(out, to)); console.log('vendor:', to); }

// Fonts: Inter and Space Grotesk from @fontsource, combined into vendor/fonts/fonts.css
const fontDir = path.join(out, 'fonts'); fs.mkdirSync(fontDir, { recursive: true });
let css = '';
for (const [pkg, weights] of [['inter', [400, 500, 600]], ['space-grotesk', [500, 700]]]) {
  const root = path.dirname(require.resolve('@fontsource/' + pkg + '/package.json'));
  fs.cpSync(path.join(root, 'files'), path.join(fontDir, pkg, 'files'), { recursive: true });
  for (const w of weights) css += fs.readFileSync(path.join(root, w + '.css'), 'utf8').replace(/url\(\.\/files\//g, 'url(' + pkg + '/files/') + '\n';
  console.log('vendor: fonts/' + pkg);
}
fs.writeFileSync(path.join(fontDir, 'fonts.css'), css);
