import { execFileSync } from 'child_process';
import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const rootDir = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const verIdx = args.indexOf('--version');
const rawVersion = verIdx !== -1 && args[verIdx + 1] ? args[verIdx + 1] : 'v1.0.0';
const version = rawVersion.startsWith('v') ? rawVersion : `v${rawVersion}`;

const distDir = path.join(rootDir, 'dist');
fs.rmSync(distDir, { recursive: true, force: true });
fs.mkdirSync(distDir, { recursive: true });

const archiveName = `Precision-Search-Router-${version}.zip`;
const archivePath = path.join(distDir, archiveName);

// Pack clean tracked/release files via git archive (never leaks ignored files)
if (fs.existsSync(path.join(rootDir, '.git'))) {
  execFileSync('git', ['-C', rootDir, 'archive', '--format=zip', '-o', archivePath, 'HEAD'], {
    stdio: 'inherit',
  });
} else {
  console.error('Error: .git directory is required to run pack-release.mjs safely.');
  process.exit(1);
}

const buf = fs.readFileSync(archivePath);
const hash = crypto.createHash('sha256').update(buf).digest('hex');
fs.writeFileSync(path.join(distDir, 'SHA256SUMS.txt'), `${hash}  ${archiveName}\n`, 'utf8');
console.log(`Packed ${archiveName} (${buf.length} bytes) | sha256=${hash}`);
