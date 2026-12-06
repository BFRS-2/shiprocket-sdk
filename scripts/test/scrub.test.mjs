// Unit tests for the scrub rules. Leak samples are assembled at runtime so this file itself passes the gate.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { findLeaks, scrubText } from '../lib/scrub.mjs';

const at = '@';
const https = 'https:' + '//';
const bucket = https + 'kr-shipmulti' + 'channel.s3.ap-southeast-1.amazon' + 'aws.com/25149/labels/label-1.pdf';
const stage = https + 'sr-multichannel-' + 'stage.s3.ap-south-1.amazon' + 'aws.com/1310/qc.png';
const samples = {
  email: 'person.name' + at + 'shiprocket.com',
  gmail: 'someone' + at + 'gmail.com',
  mobile: '98' + '10363552',
  ip: ['94', '237', '77', '195'].join('.'),
  jwt: 'eyJ' + 'hbGciOiJIUzI1NiJ9.' + 'eyJzdWIiOiIxMjM0NTY3ODkwIn0.' + 'abcdefghijklmnopqrstu',
  replica: 'resolved on sl' + 'ave2 to an address',
  preview: https + 'apidocs-' + 'preview.shipr' + 'ocket.in/guides/x/',
};

test('each sample is detected', () => {
  for (const [name, s] of Object.entries({ ...samples, bucket, stage })) {
    assert.ok(findLeaks(s).length > 0, name);
  }
});

test('scrubText rewrites every sample to something the gate accepts', () => {
  const all = Object.values({ ...samples, bucket, stage }).join('\n');
  const out = scrubText(all);
  assert.deepEqual(findLeaks(out, { thirdParty: false }), []);
  assert.match(out, /user@example\.com/);
  assert.match(out, /9876543210/);
  assert.match(out, /192\.0\.2\.1/);
  assert.match(out, /https:\/\/example\.com\/label-1\.pdf/);
  assert.match(out, /https:\/\/apidocs\.shiprocket\.in\/guides\/x\//);
  assert.match(out, /resolved on read replica/);
});

test('allowed values survive', () => {
  const keep = [
    'support' + at + 'shiprocket.in',
    'noreply' + at + 'shiprocket.com',
    'jane' + at + 'example.com',
    '9876543210',
    '192.0.2.10',
    'https://apiv2.shiprocket.in/v1/external/orders',
    'https://serviceability.shiprocket.in/v1/external/x',
    '141123221084922',
  ].join(' ');
  assert.equal(scrubText(keep), keep);
});

test('committed snapshot is a fixed point of the scrub and passes the strict gate', () => {
  for (const f of ['spec/openapi.json', 'spec/overlay.safety.yaml']) {
    const text = readFileSync(new URL(`../../${f}`, import.meta.url), 'utf8');
    assert.equal(scrubText(text), text, f);
    assert.deepEqual(findLeaks(text, { thirdParty: false }), [], f);
  }
});
