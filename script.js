/* Re-imagining Yanki · page behaviour (no dependencies)
   - scroll reveal            - reading progress + header hide/show
   - active section tracking  - contents sheet (below 1280px)
   Everything degrades gracefully: without JS all content is visible and
   "Contents" opens the list via #toc:target. */
(() => {
  'use strict';

  const root = document.documentElement;
  root.classList.add('js');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* Theme toggle ---------------------------------------------------------- */
  const themeBtn = document.querySelector('[data-theme-toggle]');
  const themeMeta = document.querySelector('meta[name="theme-color"]');
  const applyTheme = (theme, persist) => {
    root.setAttribute('data-theme', theme);
    const next = theme === 'dark' ? 'light' : 'dark';
    themeBtn.setAttribute('aria-label', `Switch to ${next} theme`);
    themeBtn.setAttribute('title', `Switch to ${next} theme`);
    if (themeMeta) themeMeta.setAttribute('content', theme === 'dark' ? '#0F1115' : '#FBFAF7');
    if (persist) { try { localStorage.setItem('theme', theme); } catch (e) { /* storage blocked */ } }
  };
  if (themeBtn) {
    applyTheme(root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light', false);
    themeBtn.addEventListener('click', () => {
      applyTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark', true);
    });
    // Follow the system setting until the visitor picks a theme themselves
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    mq.addEventListener('change', (e) => {
      let saved = null;
      try { saved = localStorage.getItem('theme'); } catch (err) { /* ignore */ }
      if (!saved) applyTheme(e.matches ? 'dark' : 'light', false);
    });
  }

  /* Scroll reveal -------------------------------------------------------- */
  const revealEls = document.querySelectorAll('.reveal');
  const showAll = () => revealEls.forEach((el) => el.classList.add('is-visible'));
  if ('IntersectionObserver' in window && !reduceMotion.matches) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    revealEls.forEach((el) => revealObserver.observe(el));
  } else {
    showAll();
  }
  window.addEventListener('beforeprint', showAll);

  /* Progress bar + header ------------------------------------------------ */
  const header = document.querySelector('.site-header');
  const bar = document.querySelector('.progress span');
  let lastY = window.scrollY;
  let ticking = false;

  const onScroll = () => {
    const y = window.scrollY;
    const max = root.scrollHeight - window.innerHeight;
    if (bar) bar.style.setProperty('--p', max > 0 ? Math.min(1, y / max).toFixed(4) : 0);
    header.classList.toggle('is-scrolled', y > 8);
    if (y > lastY + 6 && y > 240 && !root.classList.contains('toc-open')) {
      header.classList.add('is-hidden');
    } else if (y < lastY - 6 || y < 240) {
      header.classList.remove('is-hidden');
    }
    lastY = y;
    ticking = false;
    updateActive();
  };
  window.addEventListener('scroll', () => {
    if (!ticking) {
      window.requestAnimationFrame(onScroll);
      ticking = true;
    }
  }, { passive: true });
  header.addEventListener('focusin', () => header.classList.remove('is-hidden'));
  window.addEventListener('resize', () => onScroll());

  /* Active section ------------------------------------------------------- */
  const tracked = Array.from(document.querySelectorAll('[data-toc-label]'));
  const tocLinks = Array.from(document.querySelectorAll('.toc__list a[href^="#"]'));
  const current = document.querySelector('.site-header__current');
  let activeEl;

  const setActive = (el) => {
    if (el === activeEl) return;
    activeEl = el;
    const id = el ? el.id : '';
    tocLinks.forEach((a) => {
      const target = a.hash.slice(1);
      const isActive = target === id || (el && el.closest(`#${target}`) !== null && target !== '');
      if (isActive) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
    current.textContent = el ? el.dataset.tocLabel : '';
    header.classList.toggle('has-current', Boolean(el));
  };

  // The active entry is the last section (in reading order) whose top has passed 40% of the viewport.
  const updateActive = () => {
    const line = window.innerHeight * 0.4;
    let active = null;
    tracked.forEach((el) => {
      if (el.getBoundingClientRect().top <= line) active = el;
    });
    setActive(active);
  };

  onScroll();

  /* Horizontally scrollable tables: hint + edge fade only when needed ----- */
  document.querySelectorAll('[data-scroll-frame]').forEach((frame) => {
    const scroller = frame.querySelector('[data-scroller]');
    const hint = frame.parentElement.querySelector('.scroll-hint');
    if (!scroller) return;
    const update = () => {
      const scrollable = scroller.scrollWidth > scroller.clientWidth + 2;
      frame.classList.toggle('is-scrollable', scrollable);
      frame.classList.toggle('at-end', scroller.scrollLeft + scroller.clientWidth >= scroller.scrollWidth - 2);
      if (hint) hint.hidden = !scrollable;
    };
    scroller.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  /* Contents sheet (below 1280px) ---------------------------------------- */
  const toc = document.getElementById('toc');
  const openBtn = document.querySelector('[data-toc-open]');
  const closeBtn = toc.querySelector('[data-toc-close]');
  const main = document.querySelector('main');
  const wide = window.matchMedia('(min-width: 1280px)');

  const setOutsideInert = (state) => {
    [main, header].forEach((el) => { el.inert = state; });
  };
  const openToc = () => {
    toc.classList.add('is-open');
    root.classList.add('toc-open');
    openBtn.setAttribute('aria-expanded', 'true');
    toc.setAttribute('role', 'dialog');
    toc.setAttribute('aria-modal', 'true');
    setOutsideInert(true);
    (toc.querySelector('[aria-current="true"]') || closeBtn).focus();
  };
  const closeToc = (returnFocus = true) => {
    if (!toc.classList.contains('is-open')) return;
    toc.classList.remove('is-open');
    root.classList.remove('toc-open');
    openBtn.setAttribute('aria-expanded', 'false');
    toc.removeAttribute('role');
    toc.removeAttribute('aria-modal');
    setOutsideInert(false);
    if (returnFocus) openBtn.focus();
  };

  openBtn.addEventListener('click', (event) => {
    event.preventDefault();
    openToc();
  });
  closeBtn.addEventListener('click', (event) => {
    event.preventDefault();
    closeToc();
  });
  toc.addEventListener('click', (event) => {
    if (event.target.closest('.toc__list a')) closeToc(false);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') closeToc();
  });
  wide.addEventListener('change', () => { if (wide.matches) closeToc(false); });
})();
