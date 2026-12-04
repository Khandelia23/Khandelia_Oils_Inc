/**
 * KHANDELIA OILS INC. — MAIN JAVASCRIPT
 * Accessible Navigation, Scroll Header Effects & Micro-Interactions
 */

document.addEventListener('DOMContentLoaded', () => {
  initHeaderScroll();
  initMobileNav();
  initHeroVideo();
  initRoadmapAnimations();
  initBackToTop();
  initScrollProgressThread();
  initSeedToOilReveals();
  initProcessGoldenFlow();
  initJourneyGoldenTrack();
  initBannerParallax();
});

/**
 * Header sticky elevation on scroll
 */
function initHeaderScroll() {
  const header = document.querySelector('.site-header');
  if (!header) return;

  const handleScroll = () => {
    if (window.scrollY > 50) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  };

  window.addEventListener('scroll', handleScroll, { passive: true });
  handleScroll();
}

/**
 * Mobile Navigation Drawer with full accessibility (keyboard trap & focus management)
 */
function initMobileNav() {
  const toggleBtn = document.querySelector('.mobile-toggle');
  const drawer = document.querySelector('.mobile-nav-drawer');
  const closeBtn = document.querySelector('.mobile-close-btn');
  const backdrop = document.querySelector('.mobile-nav-backdrop');

  if (!toggleBtn || !drawer) return;

  const openDrawer = () => {
    drawer.classList.add('open');
    toggleBtn.classList.add('is-active');
    toggleBtn.setAttribute('aria-expanded', 'true');
    if (closeBtn) closeBtn.focus();
    document.body.style.overflow = 'hidden';
    document.body.classList.add('nav-drawer-open');
    document.documentElement.classList.add('nav-drawer-open');
  };

  const closeDrawer = () => {
    drawer.classList.remove('open');
    toggleBtn.classList.remove('is-active');
    toggleBtn.setAttribute('aria-expanded', 'false');
    toggleBtn.focus();
    document.body.style.overflow = '';
    document.body.classList.remove('nav-drawer-open');
    document.documentElement.classList.remove('nav-drawer-open');
  };

  toggleBtn.addEventListener('click', () => {
    if (drawer.classList.contains('open')) {
      closeDrawer();
    } else {
      openDrawer();
    }
  });

  if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
  if (backdrop) backdrop.addEventListener('click', closeDrawer);

  // Close on drawer container click if directly clicked
  drawer.addEventListener('click', (e) => {
    if (e.target === drawer) {
      closeDrawer();
    }
  });

  // Close on ESC key
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer.classList.contains('open')) {
      closeDrawer();
    }
  });

  // Close on navigating via drawer link
  const navLinks = drawer.querySelectorAll('.mobile-nav-item, .mobile-cta-btn');
  navLinks.forEach(link => {
    link.addEventListener('click', () => {
      closeDrawer();
    });
  });
}

/**
 * Accessible Hero Video Background Controller
 * Handles prefers-reduced-motion and tab visibility power management.
 */
function initHeroVideo() {
  const video = document.getElementById('hero-video');
  if (!video) return;

  const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (motionQuery.matches) {
    video.pause();
  }

  motionQuery.addEventListener('change', (e) => {
    if (e.matches) {
      video.pause();
    } else {
      video.play().catch(() => {});
    }
  });

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      if (!video.paused) video.pause();
    } else if (!motionQuery.matches && video.paused) {
      video.play().catch(() => {});
    }
  });
}

/**
 * Visual Industrial Roadmap Scroll Reveal & Interactive Micro-Interactions
 */
function initRoadmapAnimations() {
  const cards = document.querySelectorAll('.roadmap-milestone-card');
  if (!cards.length) return;

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          obs.unobserve(entry.target);
        }
      });
    }, {
      rootMargin: '0px 0px -40px 0px',
      threshold: 0.15
    });

    cards.forEach((card) => observer.observe(card));
  } else {
    // Fallback for older browsers
    cards.forEach((card) => card.classList.add('is-visible'));
  }
}

/**
 * Back to Top Floating Arrow Button
 * Smoothly appears when user scrolls > 350px.
 * Smoothly scrolls back to top on click.
 * Dynamically avoids overlap with Cookie Consent Banner.
 */
function initBackToTop() {
  const btn = document.getElementById('back-to-top');
  const igBtn = document.getElementById('floating-instagram-btn');
  if (!btn && !igBtn) return;

  const cookieBanner = document.getElementById('cookie-consent-banner');

  const updateBackToTop = () => {
    const isMobile = window.innerWidth <= 767;
    const isScrolled = window.scrollY > 350;

    if (btn) {
      if (isScrolled) {
        btn.classList.add('is-visible');
      } else {
        btn.classList.remove('is-visible');
      }
    }

    const bannerActive = cookieBanner && cookieBanner.classList.contains('active');
    const bannerHeight = bannerActive ? (cookieBanner.offsetHeight || 90) : 0;
    const baseBottom = bannerActive
      ? bannerHeight + (isMobile ? 16 : 24)
      : (isMobile ? 12 : 28);

    if (btn) {
      btn.style.bottom = bannerActive ? `${baseBottom}px` : '';
    }

    if (igBtn) {
      const stackOffset = (btn && isScrolled) ? (isMobile ? 44 : 58) : 0;
      if (bannerActive || stackOffset > 0) {
        igBtn.style.setProperty('bottom', `${baseBottom + stackOffset}px`, 'important');
      } else {
        igBtn.style.removeProperty('bottom');
      }
    }
  };

  window.addEventListener('scroll', updateBackToTop, { passive: true });
  window.addEventListener('resize', updateBackToTop, { passive: true });

  if (cookieBanner && window.MutationObserver) {
    const observer = new MutationObserver(updateBackToTop);
    observer.observe(cookieBanner, { attributes: true, attributeFilter: ['class', 'style'] });
  }

  updateBackToTop();

  btn.addEventListener('click', () => {
    const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({
      top: 0,
      behavior: prefersReduced ? 'auto' : 'smooth'
    });
  });
}

/**
 * Golden Scroll Progress Thread along bottom of sticky navbar
 */
function initScrollProgressThread() {
  const thread = document.getElementById('scroll-progress-thread');
  if (!thread) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) return;

  let ticking = false;
  const update = () => {
    ticking = false;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const progress = docHeight > 0 ? Math.min(1, Math.max(0, window.scrollY / docHeight)) : 0;
    thread.style.transform = `scaleX(${progress.toFixed(4)})`;
  };

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }, { passive: true });
  window.addEventListener('resize', update, { passive: true });
  update();
}

/**
 * Signature "Seed to Oil" Scroll Reveals:
 * - Editorial headings, gold underline draws, cinematic image settle, and staggered cards
 * - Play-once via IntersectionObserver, respects prefers-reduced-motion
 */
function initSeedToOilReveals() {
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  const observeGroup = (elements, revealClass) => {
    if (!elements.length) return;
    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-revealed');
          obs.unobserve(entry.target);
        }
      });
    }, {
      rootMargin: '0px 0px -32px 0px',
      threshold: 0.12
    });

    elements.forEach((el) => {
      const rect = el.getBoundingClientRect();
      el.classList.add(revealClass);
      if (rect.top < window.innerHeight * 0.94) {
        window.requestAnimationFrame(() => el.classList.add('is-revealed'));
      } else {
        observer.observe(el);
      }
    });
  };

  // 1. Section headings (exclude hero H1s so above-the-fold stays instant)
  const headings = Array.from(document.querySelectorAll(
    'main h2, .section-heading, .facility-fullscreen-title, .timeline-section-title, .process-steps-title, .products-main-title, .expeller-intro-title'
  ));
  observeGroup(headings, 'k-reveal-heading');

  // 2. Gold accent underlines
  const goldLines = Array.from(document.querySelectorAll(
    '[class*="gold-divider"], [class*="gold-line"], .title-underline, .accent-divider'
  ));
  observeGroup(goldLines, 'k-draw-line');

  // 3. Cinematic image settle (skip logos, splash, and small icons)
  const images = Array.from(document.querySelectorAll(
    '.facility-fullscreen-img, .process-stage-img, .product-card-img, .gallery-slide-img, .facility-render-img, .about-media-img, .journey-media-img'
  ));
  observeGroup(images, 'k-img-settle');

  // 4. Staggered card groups
  const cardContainers = document.querySelectorAll(
    '.highlights-grid, .pillars-grid, .process-pipeline-linear, .process-stacked-outputs, .products-grid-layout, .glance-grid, .contact-grid, .about-highlights-grid, .values-grid'
  );
  const staggeredCards = [];
  cardContainers.forEach((container) => {
    const cards = container.querySelectorAll(
      '.highlight-item, .pillar-item, .process-step-node, .product-item-card, .glance-item, .contact-info-card, .about-card, .value-card'
    );
    cards.forEach((card, idx) => {
      card.style.setProperty('--k-stagger-delay', `${Math.min(idx * 75, 300)}ms`);
      staggeredCards.push(card);
    });
  });
  observeGroup(staggeredCards, 'k-stagger-card');
}

/**
 * Our Process: Scroll-Synced Golden Flow on Arrows & Branching Connectors
 */
function initProcessGoldenFlow() {
  const flowNodes = document.querySelectorAll(
    '.process-step-arrow, .process-fork-connector, .pipeline-responsive-divider'
  );
  if (!flowNodes.length) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) {
    flowNodes.forEach((el) => el.classList.add('k-flow-illuminated'));
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('k-flow-illuminated');
        obs.unobserve(entry.target);
      }
    });
  }, { rootMargin: '0px 0px -60px 0px', threshold: 0.35 });

  flowNodes.forEach((el) => observer.observe(el));
}

/**
 * Our Journey: Scroll-Synced Golden Timeline Track Fill
 */
function initJourneyGoldenTrack() {
  const wrapper = document.querySelector('.timeline-horizontal-wrapper');
  const track = document.querySelector('.timeline-track-line');
  if (!wrapper || !track) return;

  let fill = track.querySelector('.timeline-track-fill');
  if (!fill) {
    fill = document.createElement('div');
    fill.className = 'timeline-track-fill';
    track.appendChild(fill);
  }

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) {
    track.style.setProperty('--journey-progress', '1');
    return;
  }

  let ticking = false;
  const update = () => {
    ticking = false;
    const rect = wrapper.getBoundingClientRect();
    const vh = window.innerHeight;
    const total = rect.height + vh * 0.35;
    const passed = vh * 0.75 - rect.top;
    const progress = total > 0 ? Math.min(1, Math.max(0, passed / total)) : 0;
    track.style.setProperty('--journey-progress', progress.toFixed(4));
  };

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }, { passive: true });
  window.addEventListener('resize', update, { passive: true });
  update();
}

/**
 * Subtle Depth Parallax on Page Banners & Hero
 */
function initBannerParallax() {
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) return;

  const targets = Array.from(document.querySelectorAll(
    '.hero-video-layer, [class*="-banner-bg"], [class*="-hero"] > picture > img'
  ));
  if (!targets.length) return;

  let ticking = false;
  const update = () => {
    ticking = false;
    const isDesktopOrLaptop = window.innerWidth >= 1024;
    const factor = isDesktopOrLaptop ? 0.14 : 0.05;
    const maxOffset = isDesktopOrLaptop ? 32 : 10;

    targets.forEach((el) => {
      const host = el.closest('section, header') || el.parentElement;
      if (!host) return;
      const rect = host.getBoundingClientRect();
      if (rect.bottom < 0 || rect.top > window.innerHeight) return;
      const offset = Math.max(-maxOffset, Math.min(maxOffset, -rect.top * factor));
      el.style.transform = `translate3d(0, ${offset.toFixed(1)}px, 0) scale(1.04)`;
    });
  };

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }, { passive: true });
  update();
}
