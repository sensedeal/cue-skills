// Exercise the connector's actual commands on a clean machine without signing in.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { delimiter, join } from 'node:path';

const manifest = JSON.parse(readFileSync(new URL('../connector/cli.json', import.meta.url)));
const platform = process.platform;
const terminalVersion = '2.0.2';
const temp = mkdtempSync(join(tmpdir(), 'cue-connector-'));
const env = {
  ...process.env, CUE_HOME: join(temp, 'profile'), npm_config_cache: join(temp, 'cache'),
  npm_config_ignore_scripts: 'true', npm_config_audit: 'false', npm_config_fund: 'false',
};
delete env.CUE_API_KEY;

function check(command, status, output) {
  const result = spawnSync(command, { shell: true, cwd: temp, env, encoding: 'utf8', timeout: 120000 });
  assert.equal(result.status, status, command + '\n' + (result.error ?? result.stderr));
  if (output) assert.equal(result.stdout.trim(), output);
  return result.stdout;
}

try {
  check(`npm install --no-save @cueai/cue-cli@${terminalVersion}`, 0);
  const pathKey = Object.keys(env).find(k => k.toLowerCase() === 'path');
  env[pathKey] = join(temp, 'node_modules', '.bin') + delimiter + env[pathKey];
  check('cue --version', 0, terminalVersion);
  check(manifest.init[platform], 0, '1.1.0');
  env.npm_config_offline = 'true';
  check(manifest.versionCheck.command[platform], 0, '1.1.0');
  const status = check(manifest.status[platform], 2);
  assert.doesNotMatch(status, new RegExp(manifest.statusMatch));
  check('cue --version', 0, terminalVersion);
  console.log(platform, 'connector 1.1.0 and terminal', terminalVersion, 'verified');
} finally {
  rmSync(temp, { recursive: true, force: true });
}
