(function (root) {
  const TESS_LANG = {
    es: 'spa', en: 'eng', fr: 'fra', de: 'deu', it: 'ita', pt: 'por',
    nl: 'nld', pl: 'pol', ru: 'rus', zh: 'chi_sim', ja: 'jpn', ko: 'kor',
    ar: 'ara', tr: 'tur', hi: 'hin', sv: 'swe',
  };
  function ocrLangs(source) {
    if (!source || source === 'auto') return ['eng', 'spa'];
    return [TESS_LANG[source] || 'eng'];
  }
  const api = { ocrLangs, TESS_LANG };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.OcrLangs = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
