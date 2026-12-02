/**
 * KHANDELIA OILS INC. — PRIVACY & COOKIE CONSENT
 * Aligned with DPDP Act 2023 (India) & PIPA / PIPEDA (Alberta / Canada)
 */

(function () {
  const STORAGE_KEY = 'khandelia_privacy_consent';

  document.addEventListener('DOMContentLoaded', () => {
    initConsentBanner();
  });

  function initConsentBanner() {
    const banner = document.getElementById('cookie-consent-banner');
    if (!banner) return;

    const saved = localStorage.getItem(STORAGE_KEY);
    if (!saved) {
      setTimeout(() => {
        banner.classList.add('active');
      }, 800);
    }

    const acceptBtn = document.getElementById('cookie-accept-all');
    const essentialBtn = document.getElementById('cookie-essential-only');

    if (acceptBtn) {
      acceptBtn.addEventListener('click', () => {
        saveConsent({ essential: true, analytics: true, timestamp: new Date().toISOString() });
        banner.classList.remove('active');
      });
    }

    if (essentialBtn) {
      essentialBtn.addEventListener('click', () => {
        saveConsent({ essential: true, analytics: false, timestamp: new Date().toISOString() });
        banner.classList.remove('active');
      });
    }
  }

  function saveConsent(data) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    } catch (e) {
      console.warn('Storage unavailable:', e);
    }
  }

  // Global helper to reopen preferences from footer
  window.openPrivacyPreferences = function (e) {
    if (e) e.preventDefault();
    const banner = document.getElementById('cookie-consent-banner');
    if (banner) {
      banner.classList.add('active');
      banner.scrollIntoView({ behavior: 'smooth' });
    }
  };
})();

