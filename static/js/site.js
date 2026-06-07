/* Lightweight site script — mobile nav, sticky shadow, accordions, scroll reveal. */
(function () {
  'use strict';

  // ---------- Mobile nav toggle ----------
  const toggle = document.getElementById('mobile-nav-toggle');
  const drawer = document.getElementById('mobile-nav');
  if (toggle && drawer) {
    toggle.addEventListener('click', () => {
      const open = drawer.classList.toggle('hidden') === false;
      toggle.setAttribute('aria-expanded', String(open));
    });
  }

  // ---------- Sticky shadow on scroll ----------
  const nav = document.getElementById('site-nav');
  if (nav) {
    const updateShadow = () => {
      if (window.scrollY > 8) {
        nav.classList.add('shadow-soft');
      } else {
        nav.classList.remove('shadow-soft');
      }
    };
    updateShadow();
    window.addEventListener('scroll', updateShadow, { passive: true });
  }

  // ---------- FAQ accordion ----------
  document.querySelectorAll('[data-accordion]').forEach((root) => {
    root.querySelectorAll('[data-accordion-trigger]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const item = btn.closest('[data-accordion-item]');
        if (!item) return;
        const open = item.getAttribute('data-open') === 'true';
        // Close siblings inside the same group
        root.querySelectorAll('[data-accordion-item]').forEach((el) =>
          el.setAttribute('data-open', 'false')
        );
        item.setAttribute('data-open', String(!open));
      });
    });
  });

  // ---------- Scroll-reveal animation ----------
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add('is-visible');
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.1 }
    );
    document.querySelectorAll('[data-animate]').forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll('[data-animate]').forEach((el) =>
      el.classList.add('is-visible')
    );
  }

  // ---------- Testimonial slider (simple horizontal scroller) ----------
  document.querySelectorAll('[data-slider]').forEach((slider) => {
    const prev = slider.querySelector('[data-slider-prev]');
    const next = slider.querySelector('[data-slider-next]');
    const track = slider.querySelector('[data-slider-track]');
    if (!track) return;
    const slides = Array.from(track.children);
    const trackStyle = window.getComputedStyle(track);
    const gap = Number(trackStyle.gap.replace('px', '')) || 24;
    const step = () => slides.length ? slides[0].offsetWidth + gap : track.clientWidth * 0.9;
    prev && prev.addEventListener('click', () =>
      track.scrollBy({ left: -step(), behavior: 'smooth' })
    );
    next && next.addEventListener('click', () =>
      track.scrollBy({ left: step(), behavior: 'smooth' })
    );
  });
})();
