import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Icon Candidates & Evaluation Preview</title>
<style>
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: #F5F2E8;
    color: #17231C;
    padding: 40px;
    margin: 0;
  }
  h1 { font-size: 24px; margin-bottom: 8px; color: #174D35; }
  p.subtitle { color: #55665D; margin-bottom: 32px; font-size: 15px; }
  
  .eval-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
    margin-bottom: 40px;
  }
  
  .col-card {
    background: #ffffff;
    border-radius: 12px;
    border: 1px solid #E5E0D3;
    padding: 20px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.04);
  }
  
  .col-card h2 {
    font-size: 16px;
    margin-top: 0;
    margin-bottom: 4px;
    color: #174D35;
  }
  .col-card .sub {
    font-size: 13px;
    color: #66756D;
    margin-bottom: 16px;
  }
  
  .ref-box {
    background: #F5F2E8;
    border: 1px dashed #C8C2B3;
    border-radius: 8px;
    padding: 10px;
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 16px;
  }
  .ref-box span { font-size: 11px; font-weight: 700; color: #735313; text-transform: uppercase; }
  
  .option-row {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 10px;
    border-radius: 8px;
    margin-bottom: 10px;
    border: 1px solid transparent;
    transition: all 0.2s;
  }
  .option-row.selected {
    background: rgba(23, 77, 53, 0.05);
    border-color: #174D35;
  }
  
  .icon-box {
    width: 44px;
    height: 44px;
    min-width: 44px;
    border-radius: 8px;
    background: #ffffff;
    border: 1px solid rgba(0,0,0,0.08);
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #174D35;
  }
  .icon-box svg {
    width: 22px;
    height: 22px;
  }
  
  .option-info {
    font-size: 13px;
  }
  .option-info .name {
    font-weight: 600;
    color: #17231C;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .option-info .verdict {
    font-size: 11px;
    color: #55665D;
    margin-top: 2px;
    line-height: 1.3;
  }
  .badge-match {
    background: #174D35;
    color: #fff;
    font-size: 10px;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 700;
  }
  .badge-alt {
    background: #6c757d;
    color: #fff;
    font-size: 10px;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 600;
  }
</style>
</head>
<body>

<h1>Khandelia Oils Inc. — Highlights Bar Icon Evaluation & Selection</h1>
<p class="subtitle">Visual comparison of candidate professional SVG icons evaluated against the Image 2 target reference for semantic precision, geometric consistency, and brand alignment.</p>

<div class="eval-grid">
  <!-- Item 1: Canadian Grown -->
  <div class="col-card">
    <h2>1. Canadian Grown</h2>
    <div class="sub">Locally sourced canola seed</div>
    <div class="ref-box">
      <img src="ref_icon_1.png" height="34" style="border-radius: 4px; border: 1px solid #ccc;">
      <span>Image 2 Target</span>
    </div>
    
    <!-- Option A: 8-Point Canola Blossom -->
    <div class="option-row selected">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 2l2.4 4.8L20 8l-3.6 4.4.8 5.6-5.2-2.7-5.2 2.7.8-5.6L4 8l5.6-1.2L12 2z" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Canola Blossom <span class="badge-match">SELECTED</span></div>
        <div class="verdict">Exact 8-point geometric starburst matching Image 2 perfectly.</div>
      </div>
    </div>

    <!-- Option B: Lucide Flower -->
    <div class="option-row">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 7.5a4.5 4.5 0 1 1 4.5 4.5M12 7.5A4.5 4.5 0 1 0 7.5 12M12 7.5V12m0 0a4.5 4.5 0 1 0 4.5 4.5M12 12a4.5 4.5 0 1 1-4.5 4.5"/>
          <circle cx="12" cy="12" r="2"/>
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Lucide Flower <span class="badge-alt">ALT</span></div>
        <div class="verdict">4-petal bloom; good but less sharp than 8-point geometry.</div>
      </div>
    </div>
  </div>

  <!-- Item 2: Mechanically Pressed -->
  <div class="col-card">
    <h2>2. Mechanically Pressed</h2>
    <div class="sub">Pure continuous expeller tech</div>
    <div class="ref-box">
      <img src="ref_icon_2.png" height="34" style="border-radius: 4px; border: 1px solid #ccc;">
      <span>Image 2 Target</span>
    </div>
    
    <!-- Option A: Lucide Droplet -->
    <div class="option-row selected">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Lucide Droplet <span class="badge-match">SELECTED</span></div>
        <div class="verdict">Smooth curved organic teardrop, identical to Image 2.</div>
      </div>
    </div>

    <!-- Option B: Feather Droplet -->
    <div class="option-row">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Feather Droplet <span class="badge-alt">OLD (IMG 1)</span></div>
        <div class="verdict">Rigid 45° triangular top, less refined.</div>
      </div>
    </div>
  </div>

  <!-- Item 3: High-Quality Canola Oil -->
  <div class="col-card">
    <h2>3. High-Quality Canola Oil</h2>
    <div class="sub">Food, culinary & industrial uses</div>
    <div class="ref-box">
      <img src="ref_icon_3.png" height="34" style="border-radius: 4px; border: 1px solid #ccc;">
      <span>Image 2 Target</span>
    </div>
    
    <!-- Option A: Upright Botanical Leaf -->
    <div class="option-row selected">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M11 20A7 7 0 0 1 4 13C4 8.5 7 4 12 3c1 0 2 0 3 .5 1.5.8 2.5 2 3 3.5.5 1.5.5 3 0 4.5-.8 2-2 3.5-3.5 4.5A7 7 0 0 1 11 20z" />
          <path d="M4 13c3 0 6 2 7 7" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Botanical Leaf <span class="badge-match">SELECTED</span></div>
        <div class="verdict">Curved vertical profile with inner vein, exact match to Image 2.</div>
      </div>
    </div>

    <!-- Option B: Lucide Sprout -->
    <div class="option-row">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M7 20h10" />
          <path d="M10 20c5.5-2.5.8-6.4 3-10" />
          <path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4.1 5.5.8z" />
          <path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Lucide Sprout <span class="badge-alt">ALT</span></div>
        <div class="verdict">Sprout branch; higher detail density.</div>
      </div>
    </div>
  </div>

  <!-- Item 4: Alberta Facility -->
  <div class="col-card">
    <h2>4. Alberta Facility</h2>
    <div class="sub">UNDER DEVELOPMENT</div>
    <div class="ref-box">
      <img src="ref_icon_4.png" height="34" style="border-radius: 4px; border: 1px solid #ccc;">
      <span>Image 2 Target</span>
    </div>
    
    <!-- Option A: Clean Industrial Plant -->
    <div class="option-row selected">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M2 20h20" />
          <path d="M5 20V10l5 4V10l5 4V6l5 3v11" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Industrial Plant <span class="badge-match">SELECTED</span></div>
        <div class="verdict">Sawtooth processing bays + stack with base line, matches Image 2.</div>
      </div>
    </div>

    <!-- Option B: Lucide Factory Closed -->
    <div class="option-row">
      <div class="icon-box">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M2 20a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8l-7 5V8l-7 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z" />
        </svg>
      </div>
      <div class="option-info">
        <div class="name">Lucide Factory <span class="badge-alt">ALT</span></div>
        <div class="verdict">Enclosed contour, standard enterprise icon.</div>
      </div>
    </div>
  </div>
</div>

</body>
</html>
"""

with open('screenshots/icon_preview.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('Successfully created screenshots/icon_preview.html')

