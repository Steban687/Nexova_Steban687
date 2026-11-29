import { validateApplication } from './validation.js';

const lang = document.documentElement.lang === 'en' ? 'en' : 'es';
const form = document.getElementById('application-form');
const summary = document.getElementById('error-summary');
const summaryList = document.getElementById('error-summary-list');
const success = document.getElementById('success');
const list = document.getElementById('languages-list');
const template = document.getElementById('language-row-template');
const addButton = document.getElementById('add-language');
const availableFromField = document.getElementById('availableFrom');

let nextRowId = 0;
// Keys of fields whose error is currently visible; used to revalidate while the user types.
const touched = new Set();

function localDateValue(date) {
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${date.getFullYear()}-${month}-${day}`;
}

availableFromField.min = localDateValue(new Date());

function labelFor(key) {
  const el = document.getElementById(key);
  const base = el?.dataset.label ?? key;
  const row = el?.closest('[data-language-row]');
  return row ? `${base} ${rowNumber(row)}` : base;
}

function rowNumber(row) {
  return [...list.children].indexOf(row) + 1;
}

function focusField(field) {
  if (!field) return;
  field.focus();
  field.scrollIntoView({ block: 'center' });
}

function showError(key, message) {
  const field = document.getElementById(key);
  const error = document.getElementById(`${key}-error`);
  if (!error) return;
  error.textContent = message;
  error.hidden = false;
  field?.setAttribute('aria-invalid', 'true');
}

function clearError(key) {
  const field = document.getElementById(key);
  const error = document.getElementById(`${key}-error`);
  if (error) {
    error.textContent = '';
    error.hidden = true;
  }
  field?.removeAttribute('aria-invalid');
}

function readValues() {
  const text = (id) => document.getElementById(id).value;
  const file = document.getElementById('cv').files[0];
  return {
    firstName: text('firstName'),
    lastName: text('lastName'),
    email: text('email'),
    phone: text('phone'),
    postalCode: text('postalCode'),
    city: text('city'),
    country: text('country'),
    currentRole: text('currentRole'),
    experienceYears: text('experienceYears'),
    availableFrom: text('availableFrom'),
    skills: text('skills'),
    languages: [...list.children].map((row) => {
      const id = row.dataset.languageRow;
      return { id, language: text(`language-${id}-name`), level: text(`language-${id}-level`) };
    }),
    coverLetter: text('coverLetter'),
    cv: file ? { name: file.name, type: file.type, size: file.size } : null,
    consent: document.getElementById('consent').checked,
  };
}

function allKeys() {
  const keys = [
    'firstName',
    'lastName',
    'email',
    'phone',
    'postalCode',
    'city',
    'country',
    'currentRole',
    'experienceYears',
    'availableFrom',
    'skills',
    'languages',
    'coverLetter',
    'cv',
    'consent',
  ];
  for (const row of list.children) {
    keys.push(`language-${row.dataset.languageRow}-name`, `language-${row.dataset.languageRow}-level`);
  }
  return keys;
}

function renumberRows() {
  [...list.children].forEach((row, index) => {
    row.querySelectorAll('[data-row-number]').forEach((el) => {
      el.textContent = String(index + 1);
    });
    row.querySelector('[data-remove-language]').hidden = list.children.length === 1;
  });
}

function addRow(focus) {
  const id = nextRowId++;
  const holder = document.createElement('div');
  holder.innerHTML = template.innerHTML.replaceAll('__ID__', String(id));
  const row = holder.firstElementChild;
  list.append(row);
  renumberRows();
  if (focus) row.querySelector('input').focus();
}

function resetRows() {
  list.replaceChildren();
  addRow(false);
}

function renderSummary(errors) {
  summaryList.replaceChildren();
  for (const [key, message] of Object.entries(errors)) {
    const item = document.createElement('li');
    const link = document.createElement('a');
    link.href = `#${key}`;
    link.className = 'underline';
    link.textContent = `${labelFor(key)}: ${message}`;
    link.addEventListener('click', (event) => {
      event.preventDefault();
      focusField(document.getElementById(key));
    });
    item.append(link);
    summaryList.append(item);
  }
  summary.hidden = false;
}

function validateAndShow(keys) {
  const { errors } = validateApplication(readValues(), lang);
  for (const key of keys) {
    if (errors[key]) showError(key, errors[key]);
    else clearError(key);
  }
  return errors;
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  const result = validateApplication(readValues(), lang);
  allKeys().forEach((key) => (result.errors[key] ? showError(key, result.errors[key]) : clearError(key)));

  if (!result.valid) {
    Object.keys(result.errors).forEach((key) => touched.add(key));
    renderSummary(result.errors);
    const firstInvalidField = Object.keys(result.errors)
      .map((key) => document.getElementById(key))
      .find(Boolean);
    focusField(firstInvalidField);
    return;
  }

  summary.hidden = true;
  touched.clear();
  form.hidden = true;
  success.hidden = false;
  success.focus();
});

// Validate a field when the user leaves it, and keep revalidating once it has been flagged.
function onFieldEvent(event) {
  const target = event.target;
  if (!(target instanceof HTMLElement) || !target.id || !form.contains(target)) return;
  const key = target.id;
  if (event.type === 'input' && !touched.has(key)) return;
  touched.add(key);
  validateAndShow([key]);
}

form.addEventListener('focusout', onFieldEvent);
form.addEventListener('change', onFieldEvent);
form.addEventListener('input', onFieldEvent);

addButton.addEventListener('click', () => addRow(true));
list.addEventListener('click', (event) => {
  const button = event.target.closest('[data-remove-language]');
  if (!button) return;
  button.closest('[data-language-row]').remove();
  renumberRows();
  addButton.focus();
});

form.addEventListener('reset', () => {
  resetRows();
  touched.clear();
  allKeys().forEach(clearError);
  summary.hidden = true;
  summaryList.replaceChildren();
  success.hidden = true;
  form.hidden = false;
});

document.getElementById('reset').addEventListener('click', () => {
  form.reset();
  document.getElementById('firstName').focus();
});

resetRows();
