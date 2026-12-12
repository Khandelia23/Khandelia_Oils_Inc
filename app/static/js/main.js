/**
 * KHANDELIA OILS INC. — MAIN JAVASCRIPT
 * Accessible Navigation, Scroll Header Effects & Micro-Interactions
 */

document.addEventListener('DOMContentLoaded', () => {
  initSmoothScroll();
  initHeaderScroll();
  initMobileNav();
  initHeroVideo();
  initHeroTypewriter();
  initHeroEntrance();
  initRoadmapAnimations();
  initBackToTop();
  initScrollProgressThread();
  initSeedToOilReveals();
  initProcessGoldenFlow();
  initProcessPipelineSequence();
  initJourneyGoldenTrack();
  initHighlightsSequence();
  initFacilityMediaArrival();
  initTimelineSequence();
  initBannerParallax();
  initSmartRoutePrefetch();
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
 * Ensures immediate mobile (iOS/Android) autoplay on load, retries on media readiness,
 * and gracefully falls back to poster only on strict Low Power Mode blocks.
 */
function initHeroVideo() {
  const video = document.getElementById('hero-video');
  if (!video) return;

  const soundBtn = document.getElementById('hero-sound-toggle');
  const soundLabel = soundBtn ? soundBtn.querySelector('.sound-label') : null;
  const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  video.playsInline = true;
  video.setAttribute('playsinline', '');
  video.setAttribute('webkit-playsinline', '');

  const syncSoundUI = () => {
    if (!soundBtn) return;
    const muted = video.muted;
    soundBtn.classList.toggle('is-muted', muted);
    soundBtn.setAttribute('aria-pressed', String(!muted));
    soundBtn.setAttribute('aria-label', muted ? 'Turn hero video sound on' : 'Mute hero video sound');
    if (soundLabel) {
      soundLabel.textContent = muted ? 'Tap for Sound' : 'Sound On';
    }
  };

  let gestureAttached = false;
  const attachGestureResume = () => {
    if (gestureAttached) return;
    gestureAttached = true;
    const resumeOnGesture = () => {
      if (motionQuery.matches) return;
      video.muted = true;
      video.play().then(() => {
        video.style.opacity = '1';
        syncSoundUI();
      }).catch(() => {});
    };
    window.addEventListener('touchstart', resumeOnGesture, { once: true, passive: true });
    window.addEventListener('touchmove', resumeOnGesture, { once: true, passive: true });
    window.addEventListener('pointerdown', resumeOnGesture, { once: true, passive: true });
    window.addEventListener('click', resumeOnGesture, { once: true, passive: true });
    window.addEventListener('scroll', resumeOnGesture, { once: true, passive: true });
  };

  let triedUnmuted = false;
  const attemptPlay = () => {
    if (motionQuery.matches) {
      video.pause();
      return;
    }
    if (!triedUnmuted) {
      triedUnmuted = true;
      video.muted = false;
      const unmutedPromise = video.play();
      if (unmutedPromise && typeof unmutedPromise.then === 'function') {
        unmutedPromise.then(() => {
          video.style.opacity = '1';
          syncSoundUI();
        }).catch(() => {
          // Browser blocked unmuted autoplay: immediately play muted so video runs smoothly, and show Sound toggle
          video.muted = true;
          video.defaultMuted = true;
          syncSoundUI();
          const mutedPromise = video.play();
          if (mutedPromise && typeof mutedPromise.then === 'function') {
            mutedPromise.then(() => {
              video.style.opacity = '1';
            }).catch((err) => {
              if (err && err.name === 'NotAllowedError') {
                video.style.opacity = '0';
                attachGestureResume();
              }
            });
          }
        });
      }
      return;
    }

    const playPromise = video.play();
    if (playPromise && typeof playPromise.then === 'function') {
      playPromise.then(() => {
        video.style.opacity = '1';
        syncSoundUI();
      }).catch((err) => {
        if (err && err.name === 'NotAllowedError') {
          video.style.opacity = '0';
          attachGestureResume();
        }
      });
    }
  };

  if (soundBtn) {
    soundBtn.addEventListener('click', () => {
      video.muted = !video.muted;
      if (video.paused && !motionQuery.matches) {
        video.play().catch(() => {});
      }
      syncSoundUI();
    });
    syncSoundUI();
  }

  video.addEventListener('playing', () => {
    video.style.opacity = '1';
    syncSoundUI();
  });

  ['loadedmetadata', 'loadeddata', 'canplay', 'canplaythrough'].forEach((evt) => {
    video.addEventListener(evt, () => {
      if (!motionQuery.matches && video.paused) {
        attemptPlay();
      }
    }, { passive: true });
  });

  window.addEventListener('pageshow', () => {
    if (!motionQuery.matches && video.paused) {
      attemptPlay();
    }
  }, { passive: true });

  // If splash screen is tapped/skipped on mobile, try unmuted play inside that user gesture
  const splash = document.getElementById('brand-splash-screen');
  if (splash) {
    const unlockFromSplash = () => {
      if (motionQuery.matches) return;
      video.muted = false;
      video.play().then(() => {
        video.style.opacity = '1';
        syncSoundUI();
      }).catch(() => {
        attemptPlay();
      });
    };
    splash.addEventListener('pointerdown', unlockFromSplash, { once: true, passive: true });
    splash.addEventListener('touchstart', unlockFromSplash, { once: true, passive: true });
  }

  if (motionQuery.matches) {
    video.pause();
  } else {
    attemptPlay();
    window.addEventListener('khandelia:splashDone', attemptPlay, { once: true });
  }

  motionQuery.addEventListener('change', (e) => {
    if (e.matches) {
      video.pause();
    } else {
      attemptPlay();
    }
  });

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      if (!video.paused) video.pause();
    } else if (!motionQuery.matches && video.paused) {
      attemptPlay();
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

  // Trigger subtle periodic micro-shake after hero typewriter completes (or after splash on sub-pages)
  if (igBtn && !igBtn.dataset.shakeStarted) {
    const igIcon = igBtn.querySelector('.floating-ig-icon');
    const prefersReducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (igIcon && !prefersReducedMotion) {
      const startPeriodicShake = () => {
        if (igBtn.dataset.shakeStarted) return;
        igBtn.dataset.shakeStarted = 'true';
        requestAnimationFrame(() => {
          igIcon.classList.add('is-periodic-shake');
        });
      };

      const typewriterHeadline = document.querySelector('h1.hero-heading[data-typewriter="true"]');
      if (typewriterHeadline) {
        window.addEventListener('khandelia:typewriterDone', () => {
          setTimeout(startPeriodicShake, 450);
        }, { once: true });
      } else {
        const splash = document.getElementById('brand-splash-screen');
        if (splash && splash.style.display !== 'none') {
          window.addEventListener('khandelia:splashDone', startPeriodicShake, { once: true });
        } else {
          startPeriodicShake();
        }
      }
    }
  }

  if (btn) {
    btn.addEventListener('click', () => {
      const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({
        top: 0,
        behavior: prefersReduced ? 'auto' : 'smooth'
      });
    });
  }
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
 * Key Highlights Strip: Sequential 1 -> 4 Scroll-Triggered Entrance
 * Animates each item one after another once when entering the viewport
 */
function initHighlightsSequence() {
  const grid = document.querySelector('.highlights-grid');
  if (!grid) return;

  const items = Array.from(grid.querySelectorAll('.highlight-item'));
  if (!items.length) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  items.forEach((item, idx) => {
    item.style.setProperty('--hl-delay', `${idx * 160}ms`);
  });

  grid.classList.add('has-hl-seq');

  const revealHighlights = () => {
    window.requestAnimationFrame(() => {
      grid.classList.add('is-highlights-revealed');
    });
  };

  const rect = grid.getBoundingClientRect();
  if (rect.top < window.innerHeight * 0.94 && rect.bottom > 0) {
    revealHighlights();
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        revealHighlights();
        obs.unobserve(entry.target);
      }
    });
  }, {
    rootMargin: '0px 0px -32px 0px',
    threshold: 0.15
  });

  observer.observe(grid);
  window.addEventListener('pageshow', () => {
    const r = grid.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.96) {
      revealHighlights();
    }
  });
}

/**
 * Facility Showcase: Crisp "In" Arrival Effect for 3D Rendering
 * Triggers once when split section enters viewport
 */
function initFacilityMediaArrival() {
  const media = document.querySelector('.facility-fullscreen-media');
  if (!media) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  media.classList.add('has-facility-in');

  const arrive = () => {
    window.requestAnimationFrame(() => {
      media.classList.add('is-facility-arrived');
    });
  };

  const rect = media.getBoundingClientRect();
  if (rect.top < window.innerHeight * 0.94 && rect.bottom > 0) {
    arrive();
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        arrive();
        obs.unobserve(entry.target);
      }
    });
  }, {
    rootMargin: '0px 0px -36px 0px',
    threshold: 0.14
  });

  observer.observe(media);
  window.addEventListener('pageshow', () => {
    const r = media.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.96) {
      arrive();
    }
  });
}

/**
 * Our Journey: Sequential 1 -> 7 Milestone Entrance Animation
 * Triggers once when timeline enters viewport (or immediately if visible)
 */
function initTimelineSequence() {
  const wrapper = document.querySelector('.timeline-horizontal-wrapper');
  if (!wrapper) return;

  const nodes = Array.from(wrapper.querySelectorAll('.timeline-node-item'));
  if (!nodes.length) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  nodes.forEach((node, idx) => {
    node.style.setProperty('--tl-delay', `${idx * 140}ms`);
  });

  wrapper.classList.add('has-tl-seq');

  const revealTimeline = () => {
    window.requestAnimationFrame(() => {
      wrapper.classList.add('is-timeline-revealed');
    });
  };

  const rect = wrapper.getBoundingClientRect();
  if (rect.top < window.innerHeight * 0.92 && rect.bottom > 0) {
    revealTimeline();
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        revealTimeline();
        obs.unobserve(entry.target);
      }
    });
  }, {
    rootMargin: '0px 0px -36px 0px',
    threshold: 0.12
  });

  observer.observe(wrapper);
  window.addEventListener('pageshow', () => {
    const r = wrapper.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.96) {
      revealTimeline();
    }
  });
}

/**
 * Smooth Anchor Scrolling (Preserves crisp native wheel/trackpad scroll speed)
 */
function initSmoothScroll() {
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (e) => {
      const id = anchor.getAttribute('href');
      if (!id || id === '#') return;
      const targetEl = document.querySelector(id);
      if (!targetEl) return;
      e.preventDefault();
      const top = targetEl.getBoundingClientRect().top + window.scrollY - 76;
      window.scrollTo({
        top: Math.max(0, top),
        behavior: prefersReduced ? 'auto' : 'smooth'
      });
    });
  });
}

/**
 * Hero Headline Typewriter Animation ("From Seed to Oil.")
 * - Zero layout shift via invisible ghost text in grid-area: 1 / 1
 * - Two-tone styling ("From Seed " + gold "to Oil.")
 * - Smooth blinking cursor that fades out 1.5s after completion
 * - Respects prefers-reduced-motion and syncs with splash dismissal
 */
function initHeroTypewriter() {
  const h1 = document.querySelector('h1.hero-heading[data-typewriter="true"]');
  if (!h1) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) return;

  const basePart = 'From Seed ';
  const accentPart = 'to Oil.';
  const fullText = basePart + accentPart;
  const INITIAL_DELAY_MS = 250;
  const CHAR_SPEED_MS = 72;
  const CURSOR_FADE_DELAY_MS = 1500;

  h1.innerHTML = '';
  h1.classList.add('has-typewriter');

  const ghost = document.createElement('span');
  ghost.className = 'typewriter-ghost';
  ghost.setAttribute('aria-hidden', 'true');
  ghost.appendChild(document.createTextNode(basePart));
  const ghostAccent = document.createElement('span');
  ghostAccent.className = 'hero-accent';
  ghostAccent.textContent = accentPart;
  ghost.appendChild(ghostAccent);

  const live = document.createElement('span');
  live.className = 'typewriter-live';
  live.setAttribute('aria-hidden', 'true');

  const baseTextNode = document.createTextNode('');
  const accentSpan = document.createElement('span');
  accentSpan.className = 'hero-accent';
  const cursor = document.createElement('span');
  cursor.className = 'typewriter-cursor';

  live.appendChild(baseTextNode);
  live.appendChild(accentSpan);
  live.appendChild(cursor);

  h1.appendChild(ghost);
  h1.appendChild(live);

  let started = false;
  const startTyping = () => {
    if (started) return;
    started = true;
    let index = 0;

    setTimeout(() => {
      const tick = () => {
        index += 1;
        if (index <= basePart.length) {
          baseTextNode.nodeValue = basePart.slice(0, index);
        } else {
          baseTextNode.nodeValue = basePart;
          accentSpan.textContent = accentPart.slice(0, index - basePart.length);
        }

        if (index < fullText.length) {
          setTimeout(tick, CHAR_SPEED_MS);
        } else {
          window.dispatchEvent(new CustomEvent('khandelia:typewriterDone'));
          setTimeout(() => {
            cursor.classList.add('is-done');
          }, CURSOR_FADE_DELAY_MS);
        }
      };
      tick();
    }, INITIAL_DELAY_MS);
  };

  const splash = document.getElementById('brand-splash-screen');
  if (splash && splash.style.display !== 'none') {
    window.addEventListener('khandelia:splashDone', startTyping, { once: true });
  } else {
    startTyping();
  }
}

/**
 * Page-Load Hero / Header Sequence (Runs on ALL Pages, Synced with Splash)
 */
function initHeroEntrance() {
  const heroContainer = document.querySelector(
    '.hero-content, .about-hero-content, .process-hero-content, .journey-hero-content, .contact-hero-content, .privacy-hero-content, .terms-hero-content, .page-header'
  );
  if (!heroContainer) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) return;

  const h1 = heroContainer.querySelector('h1');
  const isTypewriter = h1 && h1.hasAttribute('data-typewriter');
  if (h1 && !isTypewriter && !h1.classList.contains('k-mask-heading')) {
    const inner = document.createElement('span');
    inner.className = 'k-mask-inner';
    while (h1.firstChild) {
      inner.appendChild(h1.firstChild);
    }
    h1.appendChild(inner);
    h1.classList.add('k-mask-heading');
  }

  const siblings = Array.from(heroContainer.children).filter((el) => el !== h1 && el.tagName !== 'SCRIPT');
  siblings.forEach((el, idx) => {
    el.style.setProperty('--k-hero-delay', `${110 + idx * 85}ms`);
    el.classList.add('k-hero-item');
  });

  const triggerHero = () => {
    window.requestAnimationFrame(() => {
      if (h1 && !isTypewriter) h1.classList.add('is-revealed');
      siblings.forEach((el) => el.classList.add('is-revealed'));
    });
  };

  const splash = document.getElementById('brand-splash-screen');
  if (splash && splash.style.display !== 'none') {
    window.addEventListener('khandelia:splashDone', triggerHero, { once: true });
  } else {
    triggerHero();
  }
}

/**
 * Signature "Seed to Oil" Scroll Reveals (All Pages):
 * - Masked upward slide for section headings (h2, h3, h4)
 * - Staggered upward glide for eyebrows, paragraphs, lists & CTAs
 * - Scale-down settle (1.06 -> 1) for images, renders & diagrams
 * - Staggered card grids + bfcache/navigation safety sweep
 */
function initSeedToOilReveals() {
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  const heroSelectors = '.hero-content, .about-hero-content, .process-hero-content, .journey-hero-content, .contact-hero-content, .privacy-hero-content, .terms-hero-content, .page-header';
  const cardItemSelectors = '.highlight-item, .pillar-item, .process-step-node, .product-item-card, .glance-item, .contact-info-card, .about-card, .value-card, .milestone-card, .timeline-card, .info-card, .legal-card';

  const isInsideHeroOrCard = (el) => Boolean(el.closest(heroSelectors) || el.closest(cardItemSelectors));

  const allAnimated = [];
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
      rootMargin: '0px 0px -36px 0px',
      threshold: 0.08
    });

    elements.forEach((el) => {
      const rect = el.getBoundingClientRect();
      el.classList.add(revealClass);
      allAnimated.push(el);
      if (rect.top < window.innerHeight * 0.96) {
        window.requestAnimationFrame(() => el.classList.add('is-revealed'));
      } else {
        observer.observe(el);
      }
    });
  };

  // 1. Section headings (h2, h3, h4) with baseline mask slide
  const rawHeadings = Array.from(document.querySelectorAll(
    'main h2, main h3, main h4, .section-heading, .facility-fullscreen-title, .timeline-section-title, .process-steps-title, .products-main-title, .expeller-intro-title'
  )).filter((el) => !isInsideHeroOrCard(el) && !el.classList.contains('k-mask-heading'));

  const maskedHeadings = [];
  const fallbackHeadings = [];
  rawHeadings.forEach((heading) => {
    const hasBlockChild = Array.from(heading.children).some((c) => {
      const display = window.getComputedStyle(c).display;
      return display === 'block' || display === 'flex' || display === 'grid';
    });
    if (!hasBlockChild && heading.childNodes.length > 0) {
      const inner = document.createElement('span');
      inner.className = 'k-mask-inner';
      while (heading.firstChild) {
        inner.appendChild(heading.firstChild);
      }
      heading.appendChild(inner);
      maskedHeadings.push(heading);
    } else {
      fallbackHeadings.push(heading);
    }
  });
  observeGroup(maskedHeadings, 'k-mask-heading');
  observeGroup(fallbackHeadings, 'k-reveal-heading');

  // 2. Gold accent underlines
  const goldLines = Array.from(document.querySelectorAll(
    '[class*="gold-divider"], [class*="gold-line"], .title-underline, .accent-divider'
  ));
  observeGroup(goldLines, 'k-draw-line');

  // 3. Eyebrows, paragraphs, lists & CTA groups per section
  const glideElements = [];
  document.querySelectorAll('main section').forEach((section) => {
    const items = Array.from(section.querySelectorAll(
      '.section-eyebrow, .eyebrow, [class*="-eyebrow"], .section-lead, .section-subtitle, p, ul, ol, .cta-actions, .section-cta, .btn-group'
    )).filter((el) => {
      if (isInsideHeroOrCard(el)) return false;
      if (el.closest('.custom-select-wrapper, [role="listbox"], [role="menu"], .dropdown-menu')) return false;
      if (el.matches('.custom-select-menu, [role="listbox"], [role="menu"]')) return false;
      if (el.closest('ul, ol') && el.tagName !== 'UL' && el.tagName !== 'OL') return false;
      if (el.classList.contains('k-reveal-glide')) return false;
      return true;
    });
    items.forEach((el, idx) => {
      el.style.setProperty('--k-stagger-delay', `${Math.min(idx * 55, 240)}ms`);
      glideElements.push(el);
    });
  });
  observeGroup(glideElements, 'k-reveal-glide');

  // 4. Images, renders & process visuals (curtain + scale 1.06 -> 1 with per-section stagger)
  const imageSet = new Set(document.querySelectorAll(
    '.facility-fullscreen-img, .process-stage-img, .product-card-img, .gallery-slide-img, .facility-render-img, .about-media-img, .journey-media-img, main section img'
  ));
  const images = Array.from(imageSet).filter((img) => {
    if (img.closest(heroSelectors)) return false;
    if (img.closest('.process-pipeline-wrapper')) return false;
    if (img.classList.contains('brand-logo-img') || img.classList.contains('floating-ig-icon') || img.classList.contains('highlight-icon-img') || img.classList.contains('facility-fullscreen-img')) return false;
    const w = img.getAttribute('width');
    if (w && parseInt(w, 10) < 48) return false;
    return true;
  });
  const sectionImgCounts = new WeakMap();
  images.forEach((img) => {
    const sec = img.closest('section') || document.body;
    const idx = sectionImgCounts.get(sec) || 0;
    sectionImgCounts.set(sec, idx + 1);
    img.style.setProperty('--k-img-delay', `${Math.min(idx * 85, 255)}ms`);
  });
  observeGroup(images, 'k-img-settle');

  // 5. Staggered card groups across all pages (highlights-grid and process pipeline handled by dedicated sequences)
  const cardContainers = document.querySelectorAll(
    '.pillars-grid, .products-grid-layout, .glance-grid, .contact-grid, .about-highlights-grid, .values-grid, .timeline-cards-grid, .timeline-milestones-grid, .info-cards-grid, .contact-cards-stack'
  );
  const staggeredCards = [];
  cardContainers.forEach((container) => {
    const cards = container.querySelectorAll(cardItemSelectors);
    cards.forEach((card, idx) => {
      card.style.setProperty('--k-stagger-delay', `${Math.min(idx * 75, 300)}ms`);
      staggeredCards.push(card);
    });
  });
  observeGroup(staggeredCards, 'k-stagger-card');

  // Safety sweep on bfcache restore or anchor jump so nothing ever stays hidden
  const revealVisibleNow = () => {
    allAnimated.forEach((el) => {
      if (el.classList.contains('is-revealed')) return;
      const rect = el.getBoundingClientRect();
      if (rect.top < window.innerHeight * 0.98) {
        el.classList.add('is-revealed');
      }
    });
  };
  window.addEventListener('pageshow', revealVisibleNow);
  window.addEventListener('hashchange', () => setTimeout(revealVisibleNow, 120));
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
 * Our Process: Sequential Extraction Flow Reveal
 * Order: Step 1 -> Arrow 1 -> Step 2 -> Arrow 2 -> Step 3 -> Arrow 3 -> Step 4 -> Fork -> Steps 5 & 6
 * Triggers once when >= 30% of pipeline enters viewport (lower threshold fallback for tall mobile stacks)
 */
function initProcessPipelineSequence() {
  const wrapper = document.querySelector('.process-pipeline-wrapper');
  if (!wrapper) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  const linearNodes = Array.from(wrapper.querySelectorAll('.process-pipeline-linear > .process-step-node'));
  const linearArrows = Array.from(wrapper.querySelectorAll('.process-pipeline-linear > .process-step-arrow'));
  const fork = wrapper.querySelector('.process-fork-connector');
  const step5 = wrapper.querySelector('.process-stacked-outputs .node-oil');
  const step6 = wrapper.querySelector('.process-stacked-outputs .node-meal');

  // Strict slow 1 -> 6 sequence (700ms between step cards, arrows 250ms after preceding card)
  if (linearNodes[0]) linearNodes[0].style.setProperty('--proc-delay', '0ms');
  if (linearArrows[0]) linearArrows[0].style.setProperty('--proc-delay', '250ms');
  if (linearNodes[1]) linearNodes[1].style.setProperty('--proc-delay', '700ms');
  if (linearArrows[1]) linearArrows[1].style.setProperty('--proc-delay', '950ms');
  if (linearNodes[2]) linearNodes[2].style.setProperty('--proc-delay', '1400ms');
  if (linearArrows[2]) linearArrows[2].style.setProperty('--proc-delay', '1650ms');
  if (linearNodes[3]) linearNodes[3].style.setProperty('--proc-delay', '2100ms');
  if (fork) fork.style.setProperty('--proc-delay', '2350ms');
  if (step5) step5.style.setProperty('--proc-delay', '2800ms');
  if (step6) step6.style.setProperty('--proc-delay', '3500ms');

  wrapper.classList.add('has-pipeline-seq');

  const reveal = () => {
    window.requestAnimationFrame(() => {
      wrapper.classList.add('is-pipeline-revealed');
    });
  };

  const isTallMobile = wrapper.offsetHeight > window.innerHeight * 0.9;
  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        reveal();
        obs.unobserve(entry.target);
      }
    });
  }, {
    threshold: isTallMobile ? 0.1 : 0.3
  });

  observer.observe(wrapper);
  window.addEventListener('pageshow', () => {
    const r = wrapper.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.92 && r.bottom > 0) {
      reveal();
    }
  });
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
 * Key Highlights Strip: Sequential 1 -> 4 Scroll-Triggered Entrance
 * Animates each item one after another once when entering the viewport
 */
function initHighlightsSequence() {
  const grid = document.querySelector('.highlights-grid');
  if (!grid) return;

  const items = Array.from(grid.querySelectorAll('.highlight-item'));
  if (!items.length) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  items.forEach((item, idx) => {
    item.style.setProperty('--hl-delay', `${idx * 160}ms`);
  });

  grid.classList.add('has-hl-seq');

  const revealHighlights = () => {
    window.requestAnimationFrame(() => {
      grid.classList.add('is-highlights-revealed');
    });
  };

  const rect = grid.getBoundingClientRect();
  if (rect.top < window.innerHeight * 0.94 && rect.bottom > 0) {
    revealHighlights();
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        revealHighlights();
        obs.unobserve(entry.target);
      }
    });
  }, {
    rootMargin: '0px 0px -32px 0px',
    threshold: 0.15
  });

  observer.observe(grid);
  window.addEventListener('pageshow', () => {
    const r = grid.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.96) {
      revealHighlights();
    }
  });
}

/**
 * Facility Showcase: Crisp "In" Arrival Effect for 3D Rendering
 * Triggers once when split section enters viewport
 */
function initFacilityMediaArrival() {
  const media = document.querySelector('.facility-fullscreen-media');
  if (!media) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  media.classList.add('has-facility-in');

  const arrive = () => {
    window.requestAnimationFrame(() => {
      media.classList.add('is-facility-arrived');
    });
  };

  const rect = media.getBoundingClientRect();
  if (rect.top < window.innerHeight * 0.94 && rect.bottom > 0) {
    arrive();
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        arrive();
        obs.unobserve(entry.target);
      }
    });
  }, {
    rootMargin: '0px 0px -36px 0px',
    threshold: 0.14
  });

  observer.observe(media);
  window.addEventListener('pageshow', () => {
    const r = media.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.96) {
      arrive();
    }
  });
}

/**
 * Our Journey: Sequential 1 -> 7 Milestone Entrance Animation
 * Triggers once when timeline enters viewport (or immediately if visible)
 */
function initTimelineSequence() {
  const wrapper = document.querySelector('.timeline-horizontal-wrapper');
  if (!wrapper) return;

  const nodes = Array.from(wrapper.querySelectorAll('.timeline-node-item'));
  if (!nodes.length) return;

  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced || !('IntersectionObserver' in window)) return;

  nodes.forEach((node, idx) => {
    node.style.setProperty('--tl-delay', `${idx * 140}ms`);
  });

  wrapper.classList.add('has-tl-seq');

  const revealTimeline = () => {
    window.requestAnimationFrame(() => {
      wrapper.classList.add('is-timeline-revealed');
    });
  };

  const rect = wrapper.getBoundingClientRect();
  if (rect.top < window.innerHeight * 0.92 && rect.bottom > 0) {
    revealTimeline();
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        revealTimeline();
        obs.unobserve(entry.target);
      }
    });
  }, {
    rootMargin: '0px 0px -36px 0px',
    threshold: 0.12
  });

  observer.observe(wrapper);
  window.addEventListener('pageshow', () => {
    const r = wrapper.getBoundingClientRect();
    if (r.top < window.innerHeight * 0.96) {
      revealTimeline();
    }
  });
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

/**
 * Smart Idle & Network-Aware Route Prefetching
 * - Defers secondary route prefetch until initial load + splash settle
 * - Respects Save-Data and slow connections (2g / slow-2g)
 * - Uses intent-based hover/focus prefetch + idle document prefetch on fast networks
 */
function initSmartRoutePrefetch() {
  const conn = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
  if (conn && (conn.saveData || conn.effectiveType === 'slow-2g' || conn.effectiveType === '2g')) {
    return;
  }

  const prefetched = new Set([window.location.pathname]);
  const prefetchRoute = (url) => {
    if (!url || prefetched.has(url)) return;
    prefetched.add(url);
    try {
      const link = document.createElement('link');
      link.rel = 'prefetch';
      link.as = 'document';
      link.href = url;
      document.head.appendChild(link);
    } catch (e) {
      // Ignore prefetch errors silently
    }
  };

  // Intent-based prefetch on link hover or keyboard focus
  document.querySelectorAll('a[href^="/"]').forEach((anchor) => {
    const href = anchor.getAttribute('href');
    if (!href || href.startsWith('/static') || href.startsWith('/api')) return;
    const onIntent = () => prefetchRoute(href.split('#')[0]);
    anchor.addEventListener('pointerenter', onIntent, { once: true, passive: true });
    anchor.addEventListener('focus', onIntent, { once: true, passive: true });
  });

  // Idle background prefetch of secondary HTML routes only on fast connections (4g / unknown)
  const isSlow3G = conn && conn.effectiveType === '3g';
  if (isSlow3G) return;

  const secondaryRoutes = ['/about', '/process', '/journey', '/contact'];
  const scheduleIdlePrefetch = () => {
    const run = () => {
      secondaryRoutes.forEach((route, idx) => {
        setTimeout(() => prefetchRoute(route), idx * 350);
      });
    };
    if ('requestIdleCallback' in window) {
      window.requestIdleCallback(run, { timeout: 3000 });
    } else {
      setTimeout(run, 1800);
    }
  };

  const startAfterLoad = () => {
    const splash = document.getElementById('brand-splash-screen');
    if (splash && splash.style.display !== 'none') {
      window.addEventListener('khandelia:splashDone', () => setTimeout(scheduleIdlePrefetch, 900), { once: true });
    } else {
      setTimeout(scheduleIdlePrefetch, 1200);
    }
  };

  if (document.readyState === 'complete') {
    startAfterLoad();
  } else {
    window.addEventListener('load', startAfterLoad, { once: true });
  }
}
