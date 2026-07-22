(function () {
  'use strict';
  const list = document.querySelector('[data-bib-list]');
  if (!list) return;

  const search = document.querySelector('#bib-search');
  const year = document.querySelector('#bib-year');
  const type = document.querySelector('#bib-type');
  const area = document.querySelector('#bib-area');
  const count = document.querySelector('[data-results-count]');
  const empty = document.querySelector('[data-empty]');
  const reset = document.querySelector('[data-reset-filters]');
  const items = Array.from(list.querySelectorAll('.bib-item'));

  const normalise = (value) => (value || '').toLocaleLowerCase('it').normalize('NFD').replace(/[\u0300-\u036f]/g, '');

  function applyFilters() {
    const query = normalise(search.value.trim());
    const selectedYear = year.value;
    const selectedType = type.value;
    const selectedArea = area.value;
    let visible = 0;

    items.forEach((item) => {
      const haystack = normalise(item.textContent);
      const matches = (!query || haystack.includes(query)) &&
        (!selectedYear || item.dataset.year === selectedYear) &&
        (!selectedType || item.dataset.type === selectedType) &&
        (!selectedArea || item.dataset.area.split(' ').includes(selectedArea));
      item.hidden = !matches;
      if (matches) visible += 1;
    });

    count.textContent = `${visible} ${visible === 1 ? 'riferimento' : 'riferimenti'} visualizzati`;
    empty.hidden = visible !== 0;
  }

  [search, year, type, area].forEach((control) => {
    control.addEventListener(control === search ? 'input' : 'change', applyFilters);
  });

  reset.addEventListener('click', () => {
    search.value = '';
    year.value = '';
    type.value = '';
    area.value = '';
    applyFilters();
    search.focus();
  });

  document.querySelectorAll('[data-copy-citation]').forEach((button) => {
    button.addEventListener('click', async () => {
      const item = button.closest('.bib-item');
      const citation = item.querySelector('.bib-citation').textContent.trim();
      try {
        await navigator.clipboard.writeText(citation);
        button.textContent = 'Citazione copiata';
        setTimeout(() => { button.textContent = 'Copia citazione'; }, 1400);
      } catch (_) {
        window.prompt('Copia la citazione:', citation);
      }
    });
  });

  applyFilters();
})();
