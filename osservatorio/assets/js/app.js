(function () {
  'use strict';

  const toggle = document.querySelector('.mobile-toggle');
  const nav = document.querySelector('.desktop-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('is-open', !open);
      document.body.style.overflow = !open ? 'hidden' : '';
    });
  }

  document.querySelectorAll('.nav-button').forEach((button) => {
    button.addEventListener('click', (event) => {
      event.preventDefault();
      const item = button.closest('.nav-item');
      const isOpen = item.classList.toggle('is-open');
      button.setAttribute('aria-expanded', String(isOpen));
    });
  });

  document.addEventListener('click', (event) => {
    if (!event.target.closest('.nav-item')) {
      document.querySelectorAll('.nav-item.is-open').forEach((item) => {
        item.classList.remove('is-open');
        const button = item.querySelector('.nav-button');
        if (button) button.setAttribute('aria-expanded', 'false');
      });
    }
  });

  const topButton = document.querySelector('.back-top');
  if (topButton) {
    const updateTop = () => topButton.classList.toggle('is-visible', window.scrollY > 600);
    window.addEventListener('scroll', updateTop, { passive: true });
    updateTop();
    topButton.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  }

  document.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', async () => {
      const selector = button.getAttribute('data-copy');
      const target = document.querySelector(selector);
      if (!target) return;
      const text = target.textContent.trim();
      try {
        await navigator.clipboard.writeText(text);
        const old = button.textContent;
        button.textContent = 'Copiato';
        setTimeout(() => { button.textContent = old; }, 1400);
      } catch (error) {
        const range = document.createRange();
        range.selectNodeContents(target);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      }
    });
  });

  const current = document.body.getAttribute('data-page');
  if (current) {
    document.querySelectorAll(`[data-nav="${current}"]`).forEach((link) => link.setAttribute('aria-current', 'page'));
  }

  const year = document.querySelector('[data-current-year]');
  if (year) year.textContent = new Date().getFullYear();
})();
