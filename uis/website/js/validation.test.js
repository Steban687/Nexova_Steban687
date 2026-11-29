import { test } from 'node:test';
import assert from 'node:assert/strict';
import { MAX_CV_BYTES, MESSAGES, parseSkills, validateApplication } from './validation.js';

const valid = {
  firstName: 'Ana',
  lastName: "O'Brien-García",
  email: 'ana@example.com',
  phone: '+34 600 000 000',
  postalCode: '46001',
  city: 'Valencia',
  country: 'España',
  currentRole: 'Account Manager',
  experienceYears: '5',
  availableFrom: '',
  skills: 'ventas B2B, liderazgo, ,Excel',
  languages: [{ id: 0, language: 'Inglés', level: 'C1' }],
  coverLetter: '',
  cv: null,
  consent: true,
};

const errorKeys = (overrides, lang) => Object.keys(validateApplication({ ...valid, ...overrides }, lang).errors);

test('accepts a valid application and normalizes the data', () => {
  const result = validateApplication(valid);
  assert.equal(result.valid, true);
  assert.deepEqual(result.data.skills, ['ventas B2B', 'liderazgo', 'Excel']);
  assert.equal(result.data.experienceYears, 5);
  assert.equal(result.data.postalCode, '46001');
  assert.equal(result.data.city, 'Valencia');
  assert.equal(result.data.country, 'España');
});

test('optional fields can be left empty', () => {
  assert.equal(validateApplication({ ...valid, phone: '', currentRole: '', availableFrom: '' }).valid, true);
});

test('accepts international postal codes and valid future availability dates', () => {
  const result = validateApplication({ ...valid, postalCode: 'K1A 0B1', availableFrom: '2099-12-31' });
  assert.equal(result.valid, true);
  assert.equal(result.data.postalCode, 'K1A 0B1');
  assert.equal(result.data.availableFrom, '2099-12-31');
});

test('an empty form reports every required field', () => {
  const { errors } = validateApplication({ languages: [{ id: 0, language: '', level: '' }] });
  assert.deepEqual(Object.keys(errors).sort(), [
    'city',
    'consent',
    'country',
    'email',
    'experienceYears',
    'firstName',
    'language-0-level',
    'language-0-name',
    'lastName',
    'postalCode',
    'skills',
  ]);
});

test('whitespace-only required fields report the required message', () => {
  const { errors } = validateApplication({
    ...valid,
    firstName: '   ',
    email: '   ',
    skills: ' ,  ',
    languages: [{ id: 0, language: '  ', level: '' }],
  });

  for (const field of ['firstName', 'email', 'language-0-name']) {
    assert.equal(errors[field], MESSAGES.es.required, `${field} should be required`);
  }
  assert.equal(errors.skills, MESSAGES.es.skills);
  assert.equal(errors['language-0-level'], MESSAGES.es.languageLevel);
});

for (const [field, override] of [
  ['firstName', { firstName: 'A' }],
  ['firstName', { firstName: 'Ana123' }],
  ['email', { email: 'no-es-un-email' }],
  ['phone', { phone: 'abc' }],
  ['phone', { phone: '+(---)  --' }],
  ['postalCode', { postalCode: '12' }],
  ['postalCode', { postalCode: '!!!' }],
  ['city', { city: '  ' }],
  ['city', { city: 'x'.repeat(101) }],
  ['country', { country: '' }],
  ['country', { country: 'x'.repeat(101) }],
  ['experienceYears', { experienceYears: '-1' }],
  ['experienceYears', { experienceYears: '61' }],
  ['experienceYears', { experienceYears: '2.5' }],
  ['availableFrom', { availableFrom: '2025-02-30' }],
  ['availableFrom', { availableFrom: '2000-01-01' }],
  ['currentRole', { currentRole: 'x'.repeat(101) }],
  ['skills', { skills: ' , ' }],
  ['skills', { skills: Array.from({ length: 21 }, (_, i) => `s${i}`).join(',') }],
  ['skills', { skills: 'x'.repeat(41) }],
  ['coverLetter', { coverLetter: 'x'.repeat(1001) }],
  ['consent', { consent: false }],
]) {
  test(`rejects invalid ${field}: ${JSON.stringify(override).slice(0, 40)}`, () => {
    assert.deepEqual(errorKeys(override), [field]);
  });
}

test('validates each language row and rejects duplicates', () => {
  const keys = errorKeys({
    languages: [
      { id: 3, language: 'Inglés', level: 'C1' },
      { id: 4, language: 'inglés', level: 'B2' },
      { id: 5, language: 'Fr4', level: 'X9' },
    ],
  });
  assert.deepEqual(keys.sort(), ['language-4-name', 'language-5-level', 'language-5-name']);
});

test('requires at least one language', () => {
  assert.deepEqual(errorKeys({ languages: [] }), ['languages']);
});

test('validates the CV type and size', () => {
  const pdf = { name: 'cv.pdf', type: 'application/pdf', size: 1024 };
  assert.deepEqual(errorKeys({ cv: pdf }), []);
  assert.deepEqual(errorKeys({ cv: { name: 'cv.doc', type: '', size: 1024 } }), []);
  assert.deepEqual(errorKeys({ cv: { name: 'cv.png', type: 'image/png', size: 10 } }), ['cv']);
  assert.deepEqual(errorKeys({ cv: { ...pdf, size: MAX_CV_BYTES + 1 } }), ['cv']);
});

test('messages follow the requested language', () => {
  const es = validateApplication({ ...valid, email: 'x' }, 'es').errors.email;
  const en = validateApplication({ ...valid, email: 'x' }, 'en').errors.email;
  assert.equal(es, MESSAGES.es.email);
  assert.equal(en, MESSAGES.en.email);
});

test('parseSkills trims entries and drops empty ones', () => {
  assert.deepEqual(parseSkills(' a , b,, '), ['a', 'b']);
});
