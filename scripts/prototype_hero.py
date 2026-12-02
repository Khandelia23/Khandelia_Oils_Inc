from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1440, 'height': 880})
    page.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    
    # Hide cookie banner for clean screenshot
    page.evaluate('''() => {
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }''')
    
    # Inject enhanced styling and HTML for hero
    page.evaluate('''() => {
        const heroContent = document.querySelector('.hero-content');
        if (heroContent) {
            heroContent.innerHTML = `
              <div class="hero-eyebrow-badge">
                <span class="eyebrow-pulse-dot"></span>
                <span class="eyebrow-text">CANADIAN CANOLA PROCESSING &bull; ALBERTA FACILITY</span>
              </div>
              <h1 class="hero-heading">
                From Seed to <span class="hero-gold-glow">Oil<span class="hero-period">.</span></span>
              </h1>
              <div class="hero-gold-line"></div>
              <p class="hero-lead">
                <strong class="hero-brand-name">Khandelia Oils Inc.</strong> is working toward establishing a state-of-the-art Canadian canola processing facility in <span class="hero-highlight">Alberta</span>, dedicated to pure <span class="hero-highlight">mechanical expeller pressing</span>.
              </p>
              <div class="hero-actions">
                <a href="/journey" class="btn btn-primary hero-btn-main">
                  <span>Our Journey</span>
                  <svg class="arrow-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
                </a>
                <a href="/process" class="btn btn-outline-white hero-btn-sub">
                  <span>Our Process</span>
                </a>
              </div>
              <div class="hero-micro-metrics">
                <div class="hero-metric-chip">
                  <svg class="chip-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
                  <span>Solvent-Free Expeller</span>
                </div>
                <div class="hero-metric-chip">
                  <svg class="chip-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>
                  <span>Alberta Origin</span>
                </div>
                <div class="hero-metric-chip">
                  <svg class="chip-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
                  <span>Target: 2027</span>
                </div>
              </div>
            `;
        }
    }''')
    
    page.add_style_tag(content='''
        .hero-content {
            max-width: 820px;
            padding: 1.5rem 0;
        }
        
        /* Eyebrow Badge */
        .hero-eyebrow-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.65rem;
            padding: 0.38rem 0.95rem;
            background: rgba(10, 36, 24, 0.75);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(233, 184, 50, 0.45);
            border-radius: 9999px;
            margin-bottom: 1.25rem;
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.1);
        }
        
        .eyebrow-pulse-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #E9B832;
            box-shadow: 0 0 10px #E9B832;
            animation: pulse-dot 2s infinite ease-in-out;
        }
        
        @keyframes pulse-dot {
            0%, 100% { opacity: 1; transform: scale(1); box-shadow: 0 0 6px #E9B832; }
            50% { opacity: 0.5; transform: scale(0.85); box-shadow: 0 0 14px #E9B832; }
        }
        
        .eyebrow-text {
            font-family: var(--font-sans);
            font-size: 0.72rem;
            font-weight: 700;
            color: #F5E19A;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }
        
        /* Heading */
        .hero-heading {
            font-family: var(--font-serif);
            font-size: clamp(3.2rem, 5.5vw, 4.85rem);
            font-weight: 700;
            line-height: 1.08;
            letter-spacing: -0.025em;
            color: #FFFFFF;
            margin-bottom: 0.85rem;
            text-shadow: 0 3px 20px rgba(0, 0, 0, 0.6);
        }
        
        .hero-gold-glow {
            background: linear-gradient(135deg, #FFFFFF 0%, #F5E19A 40%, #E9B832 80%, #C9961A 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            filter: drop-shadow(0 4px 16px rgba(233, 184, 50, 0.4));
            position: relative;
        }
        
        .hero-period {
            -webkit-text-fill-color: #E9B832;
            color: #E9B832;
        }
        
        .hero-gold-line {
            width: 72px;
            height: 3px;
            background: linear-gradient(90deg, #E9B832 0%, rgba(233, 184, 50, 0) 100%);
            border-radius: 2px;
            margin-bottom: 1.35rem;
        }
        
        /* Lead Text */
        .hero-lead {
            font-family: var(--font-sans);
            font-size: clamp(1.1rem, 1.45vw, 1.32rem);
            line-height: 1.65;
            color: rgba(245, 242, 232, 0.95);
            max-width: 720px;
            margin-bottom: 2rem;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.5);
            border-left: 3px solid rgba(233, 184, 50, 0.8);
            padding-left: 1.25rem;
            background: linear-gradient(90deg, rgba(8, 25, 17, 0.5) 0%, rgba(8, 25, 17, 0) 100%);
            padding-top: 0.4rem;
            padding-bottom: 0.4rem;
            border-radius: 0 8px 8px 0;
        }
        
        .hero-brand-name {
            color: #FFFFFF;
            font-weight: 700;
        }
        
        .hero-highlight {
            color: #F5E19A;
            font-weight: 600;
        }
        
        /* Buttons */
        .hero-btn-main {
            box-shadow: 0 4px 16px rgba(233, 184, 50, 0.35);
            transition: all 0.3s ease;
        }
        .hero-btn-main:hover {
            box-shadow: 0 6px 24px rgba(233, 184, 50, 0.55);
            transform: translateY(-2px);
        }
        
        .hero-btn-sub {
            background: rgba(10, 36, 24, 0.4);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            border-color: rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
        }
        .hero-btn-sub:hover {
            background: rgba(23, 77, 53, 0.7);
            border-color: #E9B832;
            color: #FFFFFF;
            transform: translateY(-2px);
        }
        
        /* Micro Metrics */
        .hero-micro-metrics {
            display: flex;
            align-items: center;
            gap: 1.15rem;
            margin-top: 2rem;
            flex-wrap: wrap;
        }
        
        .hero-metric-chip {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            font-family: var(--font-sans);
            font-size: 0.78rem;
            font-weight: 600;
            color: rgba(245, 242, 232, 0.85);
            background: rgba(8, 25, 17, 0.6);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            padding: 0.35rem 0.75rem;
            border-radius: 6px;
            border: 1px solid rgba(255, 255, 255, 0.12);
        }
        
        .chip-icon {
            width: 14px;
            height: 14px;
            color: #E9B832;
            flex-shrink: 0;
        }
    ''')
    
    page.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\prototype_hero_text.png')
    browser.close()
    print("Prototype captured!")
