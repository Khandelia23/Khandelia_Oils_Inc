/**
 * KHANDELIA OILS INC. — CONTACT FORM JAVASCRIPT
 * Accessible validation, spam defense & REST API submission
 */

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initContactForm);
} else {
  initContactForm();
}

function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  const submitBtn = form.querySelector('button[type="submit"]');
  const alertBox = document.getElementById('form-alert');
  const startTime = Date.now();

  // Pre-select category based on URL query parameter (e.g. ?type=grower)
  try {
    const urlParams = new URLSearchParams(window.location.search);
    const param = (urlParams.get('type') || urlParams.get('category') || '').toLowerCase();
    const select = form.querySelector('#inquiry_type');
    if (param && select) {
      if (param.includes('grower') || param.includes('farmer')) {
        select.value = 'Farmer & Grower Partnerships';
      } else if (param.includes('commercial') || param.includes('offtake')) {
        select.value = 'Commercial & Offtake Inquiries';
      } else if (param.includes('equipment') || param.includes('vendor')) {
        select.value = 'Supply & Equipment Services';
      }
    }
  } catch (err) {
    console.debug('Param parsing note:', err);
  }

  const syncCustomSelect = initCustomSelect(form);

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    // Clear previous alerts
    if (alertBox) {
      alertBox.className = 'form-alert';
      alertBox.textContent = '';
      alertBox.style.display = 'none';
    }

    // 1. Honeypot Anti-Spam Check
    const honeypot = form.querySelector('input[name="website_url"]');
    if (honeypot && honeypot.value.trim() !== '') {
      console.warn('Spam bot detected via honeypot.');
      showAlert('Your inquiry could not be sent. Please try again.', 'error');
      return;
    }

    // 2. Submission Timing Check (bots submit instantly)
    const elapsedSeconds = (Date.now() - startTime) / 1000;
    if (elapsedSeconds < 1.5) {
      console.warn('Submission too fast. Likely bot automation.');
      showAlert('Please review your form details before submitting.', 'error');
      return;
    }

    // 3. Client Validation
    const fullName = form.querySelector('#full_name');
    const email = form.querySelector('#email');
    const category = form.querySelector('#inquiry_type');
    const message = form.querySelector('#message');

    if (!fullName.value.trim()) {
      showAlert('Please enter your full name.', 'error');
      fullName.focus();
      return;
    }

    if (!validateEmail(email.value.trim())) {
      showAlert('Please enter a valid business or personal email address.', 'error');
      email.focus();
      return;
    }

    if (!category.value) {
      showAlert('Please select an inquiry category.', 'error');
      const trigger = form.querySelector('#inquiry_type_trigger');
      if (trigger) trigger.focus(); else category.focus();
      return;
    }

    if (!message.value.trim() || message.value.trim().length < 10) {
      showAlert('Please write a message of at least 10 characters.', 'error');
      message.focus();
      return;
    }

    const consent = form.querySelector('#privacy_consent');
    if (consent && !consent.checked) {
      showAlert('Please confirm your privacy consent before submitting.', 'error');
      consent.focus();
      return;
    }

    // 4. API Submission Payload
    const payload = {
      full_name: fullName.value.trim(),
      email: email.value.trim(),
      inquiry_type: category.value,
      message: message.value.trim(),
      honeypot: honeypot ? honeypot.value : ''
    };

    // UI Loading State
    const originalBtnText = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = `
      <svg class="spinner" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="animation: spin 1s linear infinite; display: inline-block;">
        <circle cx="12" cy="12" r="10" stroke-opacity="0.25"></circle>
        <path d="M12 2a10 10 0 0 1 10 10" stroke-linecap="round"></path>
      </svg>
      Sending Inquiry...
    `;

    try {
      const response = await fetch('/api/v1/contact', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        body: JSON.stringify(payload)
      });

      const data = await response.json();

      if (response.ok && data.success) {
        form.reset();
        if (syncCustomSelect) syncCustomSelect();
        showAlert(
          data.message || 'Thank you for reaching out to Khandelia Oils Inc. Your inquiry has been received and our team will get in touch shortly.',
          'success'
        );
      } else {
        const errorMsg = data.detail || (data.errors && data.errors[0]?.msg) || 'Unable to submit your inquiry. Please email us directly at ryaan@khandelia.ca';
        showAlert(errorMsg, 'error');
      }
    } catch (err) {
      console.error('Submission error:', err);
      showAlert('A network connection error occurred. You can reach our team directly at ryaan@khandelia.ca', 'error');
    } finally {
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalBtnText;
    }
  });

  function showAlert(msg, type) {
    if (!alertBox) return;
    alertBox.textContent = msg;
    alertBox.className = `form-alert ${type}`;
    alertBox.style.display = 'block';
    alertBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function validateEmail(val) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(val);
  }
}

/**
 * Custom Corporate Dropdown for Inquiry Type
 * Strictly width-contained, keyboard accessible, and synced with native <select>.
 */
function initCustomSelect(form) {
  const wrapper = form.querySelector('[data-custom-select="inquiry_type"]');
  if (!wrapper) return null;

  const select = wrapper.querySelector('select');
  const trigger = wrapper.querySelector('.custom-select-trigger');
  const valueEl = wrapper.querySelector('.custom-select-value');
  const menu = wrapper.querySelector('.custom-select-menu');
  if (!select || !trigger || !valueEl || !menu) return null;

  const placeholderText = 'Select an inquiry category...';
  const selectableOptions = Array.from(select.options).filter((opt) => opt.value !== '');
  let highlightedIndex = -1;

  menu.innerHTML = '';
  const optionItems = selectableOptions.map((opt, idx) => {
    const li = document.createElement('li');
    li.className = 'custom-select-option';
    li.setAttribute('role', 'option');
    li.setAttribute('data-value', opt.value);
    li.setAttribute('aria-selected', 'false');
    li.id = `inquiry_opt_${idx}`;

    const labelSpan = document.createElement('span');
    labelSpan.textContent = opt.textContent;

    const checkSvg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    checkSvg.setAttribute('class', 'custom-select-check');
    checkSvg.setAttribute('viewBox', '0 0 24 24');
    checkSvg.setAttribute('fill', 'none');
    checkSvg.setAttribute('stroke', 'currentColor');
    checkSvg.setAttribute('stroke-width', '2.6');
    checkSvg.setAttribute('stroke-linecap', 'round');
    checkSvg.setAttribute('stroke-linejoin', 'round');
    checkSvg.setAttribute('aria-hidden', 'true');
    const poly = document.createElementNS('http://www.w3.org/2000/svg', 'polyline');
    poly.setAttribute('points', '20 6 9 17 4 12');
    checkSvg.appendChild(poly);

    li.appendChild(labelSpan);
    li.appendChild(checkSvg);

    li.addEventListener('click', (e) => {
      e.stopPropagation();
      selectValue(opt.value);
      closeMenu(true);
    });

    menu.appendChild(li);
    return li;
  });

  const syncFromSelect = () => {
    const currentVal = select.value;
    const matchedOpt = selectableOptions.find((o) => o.value === currentVal);
    if (matchedOpt) {
      valueEl.textContent = matchedOpt.textContent;
      valueEl.classList.remove('is-placeholder');
    } else {
      valueEl.textContent = placeholderText;
      valueEl.classList.add('is-placeholder');
    }
    optionItems.forEach((li, idx) => {
      const isSel = li.getAttribute('data-value') === currentVal;
      li.classList.toggle('is-selected', isSel);
      li.setAttribute('aria-selected', isSel ? 'true' : 'false');
      if (isSel) highlightedIndex = idx;
    });
  };

  const setHighlighted = (index) => {
    optionItems.forEach((li, idx) => {
      const active = idx === index;
      li.classList.toggle('is-highlighted', active);
      if (active) {
        menu.setAttribute('aria-activedescendant', li.id);
        li.scrollIntoView({ block: 'nearest' });
      }
    });
    highlightedIndex = index;
  };

  const selectValue = (val) => {
    select.value = val;
    select.dispatchEvent(new Event('change', { bubbles: true }));
    syncFromSelect();
  };

  const openMenu = () => {
    wrapper.classList.add('is-open');
    trigger.setAttribute('aria-expanded', 'true');
    const selectedIdx = optionItems.findIndex((li) => li.classList.contains('is-selected'));
    setHighlighted(selectedIdx >= 0 ? selectedIdx : 0);
  };

  const closeMenu = (focusTrigger = false) => {
    if (!wrapper.classList.contains('is-open')) return;
    wrapper.classList.remove('is-open');
    trigger.setAttribute('aria-expanded', 'false');
    menu.removeAttribute('aria-activedescendant');
    optionItems.forEach((li) => li.classList.remove('is-highlighted'));
    if (focusTrigger) trigger.focus();
  };

  trigger.addEventListener('click', (e) => {
    e.stopPropagation();
    if (wrapper.classList.contains('is-open')) {
      closeMenu(false);
    } else {
      openMenu();
    }
  });

  trigger.addEventListener('keydown', (e) => {
    const isOpen = wrapper.classList.contains('is-open');
    if (e.key === 'ArrowDown' || e.key === 'Down') {
      e.preventDefault();
      if (!isOpen) {
        openMenu();
      } else {
        setHighlighted((highlightedIndex + 1) % optionItems.length);
      }
    } else if (e.key === 'ArrowUp' || e.key === 'Up') {
      e.preventDefault();
      if (!isOpen) {
        openMenu();
      } else {
        setHighlighted((highlightedIndex - 1 + optionItems.length) % optionItems.length);
      }
    } else if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      if (!isOpen) {
        openMenu();
      } else if (highlightedIndex >= 0 && optionItems[highlightedIndex]) {
        selectValue(optionItems[highlightedIndex].getAttribute('data-value'));
        closeMenu(true);
      }
    } else if (e.key === 'Escape') {
      if (isOpen) {
        e.preventDefault();
        closeMenu(true);
      }
    } else if (e.key === 'Home' && isOpen) {
      e.preventDefault();
      setHighlighted(0);
    } else if (e.key === 'End' && isOpen) {
      e.preventDefault();
      setHighlighted(optionItems.length - 1);
    }
  });

  document.addEventListener('click', (e) => {
    if (!wrapper.contains(e.target)) {
      closeMenu(false);
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && wrapper.classList.contains('is-open')) {
      closeMenu(false);
    }
  });

  syncFromSelect();
  return syncFromSelect;
}

