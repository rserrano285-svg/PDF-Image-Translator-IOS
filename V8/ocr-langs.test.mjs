import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { ocrLangs } = require('./ocr-langs.js');

test('respeta el idioma de origen elegido', () => {
  assert.deepEqual(ocrLangs('es'), ['spa']);
  assert.deepEqual(ocrLangs('fr'), ['fra']);
  assert.deepEqual(ocrLangs('ko'), ['kor']);
});

test('detecta varios idiomas en modo automático', () => {
  const langs = ocrLangs('auto');
  assert.ok(langs.length > 1);
  assert.ok(langs.includes('eng'));
  assert.ok(langs.includes('spa'));
});
