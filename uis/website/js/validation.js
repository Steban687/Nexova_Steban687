export const LANGUAGE_LEVELS = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'native'];
export const MAX_CV_BYTES = 5 * 1024 * 1024;
export const MAX_SKILLS = 20;

const CV_EXTENSIONS = ['pdf', 'doc', 'docx'];
const CV_TYPES = [
  'application/pdf',
  'application/msword',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
];

const NAME_PATTERN = /^\p{L}[\p{L}\p{M} '.-]*$/u;
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const PHONE_PATTERN = /^\+?[0-9 ()-]{7,20}$/;
const POSTAL_CODE_PATTERN = /^[\p{L}\d][\p{L}\d -]{1,10}[\p{L}\d]$/u;

export const MESSAGES = {
  es: {
    required: 'Este campo es obligatorio.',
    nameShort: 'Debe tener al menos 2 caracteres.',
    nameChars: 'Solo puede contener letras, espacios, apóstrofos, puntos y guiones.',
    email: 'Introduce un correo electrónico válido, por ejemplo nombre@dominio.com.',
    phone: 'Introduce un teléfono válido (7 a 20 dígitos; se permiten +, espacios, guiones y paréntesis).',
    postalCode: 'Introduce un código postal válido (3-12 caracteres; letras, números, espacios y guiones).',
    locationLong: 'Máximo 100 caracteres.',
    roleLong: 'Máximo 100 caracteres.',
    experience: 'Introduce un número entero entre 0 y 60.',
    availableFrom: 'Introduce una fecha de calendario válida.',
    availableFromPast: 'La fecha de disponibilidad debe ser hoy o posterior.',
    skills: 'Indica al menos una habilidad.',
    skillsMax: 'Indica un máximo de 20 habilidades.',
    skillLong: 'Cada habilidad puede tener como máximo 40 caracteres.',
    languageName: 'Indica el idioma (solo letras, entre 2 y 40 caracteres).',
    languageLevel: 'Selecciona un nivel.',
    languageDuplicate: 'Este idioma ya está en la lista.',
    languagesMin: 'Añade al menos un idioma.',
    coverLong: 'Máximo 1000 caracteres.',
    cvType: 'El archivo debe ser PDF, DOC o DOCX.',
    cvSize: 'El archivo no puede superar los 5 MB.',
    consent: 'Debes aceptar el tratamiento de datos para continuar.',
  },
  en: {
    required: 'This field is required.',
    nameShort: 'It must be at least 2 characters long.',
    nameChars: 'It may only contain letters, spaces, apostrophes, periods and hyphens.',
    email: 'Enter a valid email address, for example name@domain.com.',
    phone: 'Enter a valid phone number (7 to 20 digits; +, spaces, hyphens and parentheses allowed).',
    postalCode: 'Enter a valid postal code (3-12 characters; letters, numbers, spaces and hyphens).',
    locationLong: 'Maximum 100 characters.',
    roleLong: 'Maximum 100 characters.',
    experience: 'Enter a whole number between 0 and 60.',
    availableFrom: 'Enter a valid calendar date.',
    availableFromPast: 'The availability date must be today or later.',
    skills: 'Enter at least one skill.',
    skillsMax: 'Enter at most 20 skills.',
    skillLong: 'Each skill can be at most 40 characters long.',
    languageName: 'Enter the language (letters only, 2 to 40 characters).',
    languageLevel: 'Select a level.',
    languageDuplicate: 'This language is already in the list.',
    languagesMin: 'Add at least one language.',
    coverLong: 'Maximum 1000 characters.',
    cvType: 'The file must be a PDF, DOC or DOCX.',
    cvSize: 'The file cannot exceed 5 MB.',
    consent: 'You must accept the data processing to continue.',
  },
};

export function parseSkills(raw) {
  return String(raw ?? '')
    .split(',')
    .map((skill) => skill.trim())
    .filter(Boolean);
}

function validateName(value, m) {
  if (!value) return m.required;
  if (value.length < 2) return m.nameShort;
  if (!NAME_PATTERN.test(value)) return m.nameChars;
  return '';
}

function isValidISODate(value) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const date = new Date(`${value}T00:00:00.000Z`);
  return !Number.isNaN(date.getTime()) && date.toISOString().slice(0, 10) === value;
}

function todayISODate(date = new Date()) {
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${String(date.getFullYear()).padStart(4, '0')}-${month}-${day}`;
}

/**
 * Validates every field of the application form.
 * `values.languages` rows carry the DOM `id` so errors can be mapped back to their inputs
 * using the keys `language-<id>-name` and `language-<id>-level`.
 */
export function validateApplication(values, lang = 'es') {
  const m = MESSAGES[lang] ?? MESSAGES.es;
  const errors = {};
  const text = (key) => String(values[key] ?? '').trim();

  const firstName = validateName(text('firstName'), m);
  if (firstName) errors.firstName = firstName;
  const lastName = validateName(text('lastName'), m);
  if (lastName) errors.lastName = lastName;

  if (!text('email')) errors.email = m.required;
  else if (text('email').length > 254 || !EMAIL_PATTERN.test(text('email'))) errors.email = m.email;

  if (text('phone') && !PHONE_PATTERN.test(text('phone'))) errors.phone = m.phone;
  else if (text('phone') && text('phone').replace(/\D/g, '').length < 7) errors.phone = m.phone;

  const postalCode = text('postalCode');
  if (!postalCode) errors.postalCode = m.required;
  else if (postalCode.length > 12 || !POSTAL_CODE_PATTERN.test(postalCode)) errors.postalCode = m.postalCode;

  const city = text('city');
  if (!city) errors.city = m.required;
  else if (city.length > 100) errors.city = m.locationLong;

  const country = text('country');
  if (!country) errors.country = m.required;
  else if (country.length > 100) errors.country = m.locationLong;

  if (text('currentRole').length > 100) errors.currentRole = m.roleLong;

  const experience = text('experienceYears');
  if (!experience) errors.experienceYears = m.required;
  else if (!/^\d+$/.test(experience) || Number(experience) > 60) errors.experienceYears = m.experience;

  const availableFrom = text('availableFrom');
  if (availableFrom && !isValidISODate(availableFrom)) errors.availableFrom = m.availableFrom;
  else if (availableFrom && availableFrom < todayISODate()) errors.availableFrom = m.availableFromPast;

  const skills = parseSkills(values.skills);
  if (skills.length === 0) errors.skills = m.skills;
  else if (skills.length > MAX_SKILLS) errors.skills = m.skillsMax;
  else if (skills.some((skill) => skill.length > 40)) errors.skills = m.skillLong;

  const languages = Array.isArray(values.languages) ? values.languages : [];
  if (languages.length === 0) errors.languages = m.languagesMin;
  const seen = new Set();
  for (const row of languages) {
    const name = String(row.language ?? '').trim();
    if (!name) errors[`language-${row.id}-name`] = m.required;
    else if (name.length < 2 || name.length > 40 || !NAME_PATTERN.test(name)) {
      errors[`language-${row.id}-name`] = m.languageName;
    } else if (seen.has(name.toLowerCase())) errors[`language-${row.id}-name`] = m.languageDuplicate;
    else seen.add(name.toLowerCase());
    if (!LANGUAGE_LEVELS.includes(row.level)) errors[`language-${row.id}-level`] = m.languageLevel;
  }

  if (text('coverLetter').length > 1000) errors.coverLetter = m.coverLong;

  const cv = values.cv;
  if (cv) {
    const extension = String(cv.name ?? '').split('.').pop().toLowerCase();
    if (!CV_EXTENSIONS.includes(extension) || (cv.type && !CV_TYPES.includes(cv.type))) errors.cv = m.cvType;
    else if (cv.size > MAX_CV_BYTES) errors.cv = m.cvSize;
  }

  if (values.consent !== true) errors.consent = m.consent;

  const valid = Object.keys(errors).length === 0;
  return {
    valid,
    errors,
    data: valid
      ? {
          firstName: text('firstName'),
          lastName: text('lastName'),
          email: text('email'),
          phone: text('phone') || undefined,
          postalCode,
          city,
          country,
          currentRole: text('currentRole') || undefined,
          experienceYears: Number(experience),
          availableFrom: availableFrom || undefined,
          skills,
          languages: languages.map(({ language, level }) => ({ language: language.trim(), level })),
          coverLetter: text('coverLetter') || undefined,
          cvName: cv ? cv.name : undefined,
        }
      : undefined,
  };
}
