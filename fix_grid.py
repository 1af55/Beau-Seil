#!/usr/bin/env python3
# Rebuild the vehicle-grid block to ensure all vehicle-card divs are inside it
import io
p = 'index.html'
with io.open(p, 'r', encoding='utf-8') as f:
    s = f.read()
start = s.find('<div class="vehicle-grid">')
if start == -1:
    print('vehicle-grid start not found')
    raise SystemExit(1)
end = s.find('\n        <div style="text-align: center;">', start)
if end == -1:
    # fallback: find the closing section marker
    end = s.find('</section>', start)
    if end == -1:
        print('end marker not found')
        raise SystemExit(1)
# Build correct grid HTML (keeps same content as intended)
new_grid = '''<div class="vehicle-grid">
            <div class="vehicle-card">
                <div class="image-carousel">
                    <img src="image/img1.avif" alt="Toyota (Prius) - BeauSoleil" class="vehicle-image active">
                    <img src="image/img2.jpg" alt="Toyota (Prius) - BeauSoleil" class="vehicle-image">
                    <img src="image/img3.jpg" alt="Toyota (Prius) - BeauSoleil" class="vehicle-image">
                    <button class="carousel-btn prev" onclick="changeSlide(this, -1)">❮</button>
                    <button class="carousel-btn next" onclick="changeSlide(this, 1)">❯</button>
                    <div class="carousel-dots">
                        <span class="dot active" onclick="currentSlide(this, 0)"></span>
                        <span class="dot" onclick="currentSlide(this, 1)"></span>
                        <span class="dot" onclick="currentSlide(this, 2)"></span>
                    </div>
                </div>
                <div class="vehicle-info">
                    <h3 class="vehicle-title">Toyota (Prius2023)</h3>
                    <div class="vehicle-price">37 990 € TTC</div>
                    <div class="vehicle-features">
                        <span class="feature-badge">1ère main</span>
                        <span class="feature-badge">Contrôlée</span>
                        <span class="feature-badge">Garantie 6 mois</span>
                    </div>
                    <p>45 000 km • Essence • Manuelle</p>
                    <div class="vehicle-actions">
                        <button class="btn btn-primary btn-small">Voir détails</button>
                        <button class="btn btn-secondary btn-small">Réserver un essai</button>
                    </div>
                </div>
            </div>

            <div class="vehicle-card">
                <div class="image-carousel">
                    <img src="image/pv1.avif" alt="Honda (Civic, CR-V, Accord) - BeauSoleil" class="vehicle-image active">
                    <img src="image/pv2.png" alt="Honda (Civic, CR-V, Accord) - BeauSoleil" class="vehicle-image">
                    <img src="image/pv3.avif" alt="Honda (Civic, CR-V, Accord) - BeauSoleil" class="vehicle-image">
                    <button class="carousel-btn prev" onclick="changeSlide(this, -1)">❮</button>
                    <button class="carousel-btn next" onclick="changeSlide(this, 1)">❯</button>
                    <div class="carousel-dots">
                        <span class="dot active" onclick="currentSlide(this, 0)"></span>
                        <span class="dot" onclick="currentSlide(this, 1)"></span>
                        <span class="dot" onclick="currentSlide(this, 2)"></span>
                    </div>
                </div>
                <div class="vehicle-info">
                    <h3 class="vehicle-title">Honda (Civic, CR-V, Accord)</h3>
                    <div class="vehicle-price">74 500 € TTC</div>
                    <div class="vehicle-features"> 
                        <span class="feature-badge">1ème main</span>
                        <span class="feature-badge">Contrôlée</span>
                        <span class="feature-badge">Garantie 12 mois</span>
                    </div>
                    <p>32 000 km • Diesel • Automatique</p>
                    <div class="vehicle-actions">
                        <button class="btn btn-primary btn-small">Voir détails</button>
                        <button class="btn btn-secondary btn-small">Réserver un essai</button>
                    </div>
                </div>
            </div>

            <div class="vehicle-card">
                <div class="image-carousel">
                    <img src="image/ss1.jpg" alt="Nissan (Qashqai, Leaf 2020) - BeauSoleil" class="vehicle-image active">
                    <img src="image/ss2.png" alt="Nissan (Qashqai, Leaf 2020) - BeauSoleil" class="vehicle-image">
                    <img src="image/ss3.jpg" alt="Nissan (Qashqai, Leaf 2020) - BeauSoleil" class="vehicle-image">
                    <button class="carousel-btn prev" onclick="changeSlide(this, -1)">❮</button>
                    <button class="carousel-btn next" onclick="changeSlide(this, 1)">❯</button>
                    <div class="carousel-dots">
                        <span class="dot active" onclick="currentSlide(this, 0)"></span>
                        <span class="dot" onclick="currentSlide(this, 1)"></span>
                        <span class="dot" onclick="currentSlide(this, 2)"></span>
                    </div>
                </div>
                <div class="vehicle-info">
                    <h3 class="vehicle-title">Nissan (Qashqai, Leaf 2020)</h3>
                    <div class="vehicle-price">32 900 € TTC</div>
                    <div class="vehicle-features">
                        <span class="feature-badge">1ère main</span>
                        <span class="feature-badge">Contrôlée</span>
                        <span class="feature-badge">Garantie 12 mois</span>
                    </div>
                    <p>58 000 km • Diesel • Automatique</p>
                    <div class="vehicle-actions">
                        <button class="btn btn-primary btn-small">Voir détails</button>
                        <button class="btn btn-secondary btn-small">Réserver un essai</button>
                    </div>
                </div>
            </div>

            <div class="vehicle-card">
                <div class="image-carousel">
                    <img src="image/dd1.jpg" alt="Suzuki (Desire, Jimny) - BeauSoleil" class="vehicle-image active">
                    <img src="image/dd2.jpg" alt="Suzuki (Desire, Jimny) - BeauSoleil" class="vehicle-image">
                    <img src="image/dd3.jpg" alt="Suzuki (Desire, Jimny) - BeauSoleil" class="vehicle-image">
                    <button class="carousel-btn prev" onclick="changeSlide(this, -1)">❮</button>
                    <button class="carousel-btn next" onclick="changeSlide(this, 1)">❯</button>
                    <div class="carousel-dots">
                        <span class="dot active" onclick="currentSlide(this, 0)"></span>
                        <span class="dot" onclick="currentSlide(this, 1)"></span>
                        <span class="dot" onclick="currentSlide(this, 2)"></span>
                    </div>
                </div>
                <div class="vehicle-info">
                    <h3 class="vehicle-title">Suzuki (Desire, Jimny)</h3>
                    <div class="vehicle-price">32 900 € TTC</div>
                    <div class="vehicle-features">
                        <span class="feature-badge">1ère main</span>
                        <span class="feature-badge">Contrôlée</span>
                        <span class="feature-badge">Garantie 12 mois</span>
                    </div>
                    <p>58 000 km • Diesel • Automatique</p>
                    <div class="vehicle-actions">
                        <button class="btn btn-primary btn-small">Voir détails</button>
                        <button class="btn btn-secondary btn-small">Réserver un essai</button>
                    </div>
                </div>
            </div>

            <div class="vehicle-card">
                <div class="image-carousel">
                    <img src="image/a1.jpg" alt="Mitsubishi (Outlander PHEV) - BeauSoleil" class="vehicle-image active">
                    <img src="image/a2.jpg" alt="Mitsubishi (Outlander PHEV) - BeauSoleil" class="vehicle-image">
                    <img src="image/a3.jpg" alt="Mitsubishi (Outlander PHEV) - BeauSoleil" class="vehicle-image">
                    <button class="carousel-btn prev" onclick="changeSlide(this, -1)">❮</button>
                    <button class="carousel-btn next" onclick="changeSlide(this, 1)">❯</button>
                    <div class="carousel-dots">
                        <span class="dot active" onclick="currentSlide(this, 0)"></span>
                        <span class="dot" onclick="currentSlide(this, 1)"></span>
                        <span class="dot" onclick="currentSlide(this, 2)"></span>
                    </div>
                </div>
                <div class="vehicle-info">
                    <h3 class="vehicle-title">Mitsubishi (Outlander PHEV)</h3>
                    <div class="vehicle-price">74 500 € TTC</div>
                    <div class="vehicle-features"> 
                        <span class="feature-badge">1ème main</span>
                        <span class="feature-badge">Contrôlée</span>
                        <span class="feature-badge">Garantie 12 mois</span>
                    </div>
                    <p>32 000 km • Diesel • Automatique</p>
                    <div class="vehicle-actions">
                        <button class="btn btn-primary btn-small">Voir détails</button>
                        <button class="btn btn-secondary btn-small">Réserver un essai</button>
                    </div>
                </div>
            </div>
        </div>

        <div style="text-align: center;">
            <button class="btn btn-primary">Afficher tout le stock</button>
        </div>'''

# Replace original block
before = s[:start]
after = s[end+1:]  # skip the newline before the button marker
ns = before + new_grid + after
with io.open(p, 'w', encoding='utf-8') as f:
    f.write(ns)
print('vehicle-grid rebuilt')
