import os
import subprocess

ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/beb6262c-0a74-4092-a1cb-418dc305d09a"
BRAND_DIR = "/home/antigravity/lleodumont/projetos/brand"

logo_path = f"file://{BRAND_DIR}/logo.webp"
bg1 = f"file://{ARTIFACT_DIR}/agro_producer_cprf_1796071785501.jpg"
bg2 = f"file://{ARTIFACT_DIR}/farmer_left_silos_1796071962342.jpg"
bg3 = f"file://{BRAND_DIR}/caso-divida.webp"

ads = [
    {
        "id": "arte_petri_brandt_estilo_01",
        "bg": bg1,
        "bg_pos": "center center",
        "line1": "Saiba que você",
        "pill": "pode alongar",
        "line2": "sua dívida rural",
        "accent_color": "#2DD4BF",  # Teal sofisticado igual ao image.png
        "qualifier": "Para dívidas rurais acima de R$500.000.",
        "support": "A legislação do crédito rural prevê a repactuação do cronograma de pagamento com base na sua capacidade real de pagamento.",
        "area": "DIREITO DO AGRONEGÓCIO"
    },
    {
        "id": "arte_petri_brandt_estilo_02",
        "bg": bg2,
        "bg_pos": "left center",
        "line1": "Cédula de Crédito:",
        "pill": "você pode alongar",
        "line2": "o prazo das parcelas",
        "accent_color": "#E5A93C",  # Dourado premium da Petri & Brandt
        "qualifier": "Para dívidas rurais acima de R$500.000.",
        "support": "Existem mecanismos previstos no Manual de Crédito Rural (MCR) e na Súmula 298 do STJ para prorrogação do financiamento.",
        "area": "DEFESA DO PRODUTOR RURAL"
    },
    {
        "id": "arte_petri_brandt_estilo_03",
        "bg": bg3,
        "bg_pos": "left center",
        "line1": "Dificuldade na safra?",
        "pill": "saiba como alongar",
        "line2": "o seu financiamento",
        "accent_color": "#C2A691",  # Areia refinada institucional
        "qualifier": "Para dívidas rurais acima de R$500.000.",
        "support": "Em casos de quebra de colheita ou variação de preços, a lei permite readequar as datas de vencimento da operação.",
        "area": "ADVOCACIA AGRONEGÓCIO"
    }
]

html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,900;1,600;1,700&family=Rubik:wght@400;500;600;700;800;900&family=DM+Sans:wght@400;500;700&display=swap');

  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
  }

  body {
    width: 1080px;
    height: 1080px;
    position: relative;
    overflow: hidden;
    background-color: #0b111e;
    font-family: 'DM Sans', sans-serif;
  }

  /* Fotografia Cinematográfica de Fundo */
  .bg-image {
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    background-image: url('__BG_URL__');
    background-size: cover;
    background-position: __BG_POS__;
    z-index: 1;
  }

  /* Vinheta / Gradiente refinado na direita para dar legibilidade máxima */
  .vignette-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    background: radial-gradient(circle at 82% 28%, rgba(15, 23, 42, 0.72) 0%, rgba(15, 23, 42, 0.45) 45%, rgba(0, 0, 0, 0.15) 80%),
                linear-gradient(to right, rgba(0,0,0,0) 25%, rgba(12, 18, 33, 0.68) 58%, rgba(10, 16, 29, 0.92) 100%),
                linear-gradient(to top, rgba(10, 16, 29, 0.95) 0%, rgba(10, 16, 29, 0.3) 25%, transparent 60%);
    z-index: 2;
  }

  /* Bloco de Headline no Canto Superior Direito (Idêntico ao image.png) */
  .headline-block {
    position: absolute;
    top: 75px;
    right: 55px;
    width: 535px;
    z-index: 10;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }

  .line-serif-1 {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 58px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.08;
    letter-spacing: -0.5px;
    text-shadow: 0 4px 20px rgba(0,0,0,0.7);
  }

  /* Pílula translúcida com borda suave (Exata réplica do [ renegocia ] do image.png) */
  .pill-badge-wrap {
    margin: 8px 0;
  }

  .pill-badge {
    display: inline-block;
    padding: 2px 28px 6px 28px;
    background: rgba(255, 255, 255, 0.13);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1.8px solid rgba(255, 255, 255, 0.45);
    border-radius: 999px;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.38), inset 0 1px 2px rgba(255, 255, 255, 0.3);
  }

  .pill-badge span {
    font-family: 'Playfair Display', Georgia, serif;
    font-style: italic;
    font-weight: 600;
    font-size: 54px;
    color: #FFFFFF;
    letter-spacing: 0.5px;
    text-shadow: 0 2px 10px rgba(0,0,0,0.6);
  }

  .line-serif-2 {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 58px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.08;
    letter-spacing: -0.5px;
    text-shadow: 0 4px 20px rgba(0,0,0,0.7);
  }

  /* Linha fina de acento colorida abaixo do título */
  .accent-rule {
    width: 100%;
    height: 3px;
    background: __ACCENT_COLOR__;
    margin: 18px 0 22px 0;
    border-radius: 2px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
  }

  /* Filtro Mandatório: Para dívidas rurais acima de R$500.000. (Texto MAIOR e de alto impacto) */
  .qualifier-pill {
    background: linear-gradient(135deg, rgba(23, 32, 61, 0.96), rgba(15, 21, 40, 0.98));
    border: 1.5px solid rgba(194, 166, 145, 0.6);
    border-left: 6px solid __ACCENT_COLOR__;
    border-radius: 8px;
    padding: 13px 18px;
    margin-bottom: 15px;
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.5);
    width: 100%;
  }

  .qualifier-text {
    font-family: 'Rubik', sans-serif;
    font-size: 23px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.3px;
    line-height: 1.25;
  }

  .support-text {
    font-family: 'DM Sans', sans-serif;
    font-size: 16.5px;
    font-weight: 500;
    color: #E2E8F0;
    line-height: 1.45;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.8);
    margin-bottom: 22px;
    padding-left: 2px;
  }

  /* Botão CTA Direto para WhatsApp (Mandatório do Usuário) */
  .cta-badge {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    background: #FFFFFF;
    color: #111827;
    padding: 13px 24px;
    border-radius: 999px;
    font-family: 'Rubik', sans-serif;
    font-weight: 800;
    font-size: 15px;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.55), 0 0 18px rgba(255, 255, 255, 0.35);
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }

  .cta-badge svg {
    width: 22px;
    height: 22px;
    fill: #25D366;
  }

  .cta-subtext {
    margin-top: 11px;
    font-family: 'Rubik', sans-serif;
    font-size: 14px;
    font-weight: 700;
    color: #F8FAFC;
    text-shadow: 0 2px 8px rgba(0, 0, 0, 0.9);
  }

  /* Curva Orgânica Sofisticada no Canto Inferior Direito (IDÊNTICO ao image.png) */
  .corner-badge-wrap {
    position: absolute;
    bottom: -35px;
    right: -35px;
    width: 500px;
    height: 395px;
    z-index: 20;
    pointer-events: none;
  }

  .corner-svg {
    width: 100%;
    height: 100%;
  }

  /* Conteúdo Institucional dentro do canto inferior direito */
  .corner-content {
    position: absolute;
    bottom: 52px;
    right: 52px;
    z-index: 25;
    width: 350px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
  }

  /* LOGO ÚNICA DA PETRI & BRANDT */
  .brand-logo-img {
    height: 52px;
    object-fit: contain;
    filter: drop-shadow(0 2px 10px rgba(0,0,0,0.5)) brightness(0) invert(1);
    margin-bottom: 12px;
  }

  .corner-divider {
    width: 180px;
    height: 1.5px;
    background: linear-gradient(90deg, transparent, rgba(194, 166, 145, 0.85), transparent);
    margin-bottom: 9px;
  }

  .corner-area {
    font-family: 'Rubik', sans-serif;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #F1F5F9;
    text-transform: uppercase;
    margin-bottom: 3px;
  }

  .corner-oab {
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 1px;
    color: #94A3B8;
  }
</style>
</head>
<body>

  <!-- Imagem de Fundo de Alta Resolução -->
  <div class="bg-image"></div>
  <div class="vignette-overlay"></div>

  <!-- Bloco de Headline Superior Direito (Estilo Editorial Premium image.png) -->
  <div class="headline-block">
    <div class="line-serif-1">__LINE_1__</div>
    <div class="pill-badge-wrap">
      <div class="pill-badge">
        <span>__PILL__</span>
      </div>
    </div>
    <div class="line-serif-2">__LINE_2__</div>
    
    <div class="accent-rule"></div>

    <!-- Filtro Mandatório com Texto Maior -->
    <div class="qualifier-pill">
      <div class="qualifier-text">__QUALIFIER__</div>
    </div>

    <!-- Subtexto Jurídico Informativo / Sem Promessa Exagerada -->
    <div class="support-text">__SUPPORT__</div>

    <!-- CTA Mandatório WhatsApp -->
    <div class="cta-badge">
      <svg viewBox="0 0 24 24">
        <path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.969.54 1.861.855 2.796.855 3.18 0 5.767-2.587 5.767-5.766.001-3.18-2.585-5.766-5.767-5.766zm3.393 8.199c-.145.407-.741.77-1.028.818-.287.049-.652.072-2.102-.533-1.854-.775-3.053-2.678-3.146-2.802-.093-.124-.755-1.004-.755-1.916 0-.912.477-1.36.646-1.545.17-.186.372-.232.496-.232.124 0 .248.001.356.006.114.006.267-.043.418.321.155.372.527 1.285.573 1.378.046.093.078.201.016.325-.062.124-.093.201-.186.31-.093.109-.196.243-.28.326-.093.093-.19.195-.082.381.109.186.482.795 1.035 1.287.712.634 1.312.83 1.498.923.186.093.295.078.403-.046.109-.124.465-.542.589-.728.124-.186.248-.155.418-.093.17.062 1.085.511 1.271.604.186.093.31.14.356.217.046.078.046.45-.099.857z"/>
      </svg>
      CLIQUE EM "ENVIAR MENSAGEM"
    </div>
    <div class="cta-subtext">👉 Toque em enviar mensagem e entenda a saída.</div>
  </div>

  <!-- Canto Inferior Direito Curvado (Identidade Visual Petri & Brandt) -->
  <div class="corner-badge-wrap">
    <svg class="corner-svg" viewBox="0 0 500 395" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <!-- Gradiente da banca: Ink Blue profundo (#17203d) -->
        <linearGradient id="cornerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#1B2644"/>
          <stop offset="60%" stop-color="#121A30"/>
          <stop offset="100%" stop-color="#0A0F1D"/>
        </linearGradient>
        <filter id="shadowFilter" x="-10%" y="-10%" width="130%" height="130%">
          <feDropShadow dx="-8" dy="-8" stdDeviation="18" flood-color="#000000" flood-opacity="0.65"/>
        </filter>
      </defs>
      <!-- Arco curvo orgânico exatamente igual ao image.png -->
      <path d="M500 0 C310 30 145 150 0 395 L500 395 Z" fill="url(#cornerGrad)" filter="url(#shadowFilter)"/>
      <path d="M500 0 C310 30 145 150 0 395" stroke="__ACCENT_COLOR__" stroke-width="2.5" stroke-opacity="0.8" fill="none"/>
    </svg>

    <div class="corner-content">
      <!-- Logo Oficial Única -->
      <img src="__LOGO_URL__" class="brand-logo-img" alt="Petri & Brandt Advogados">
      <div class="corner-divider"></div>
      <div class="corner-area">__AREA__</div>
      <div class="corner-oab">OAB/SP • OAB/ES • OAB/PR</div>
    </div>
  </div>

</body>
</html>
"""

for ad in ads:
    html_content = html_template.replace("__BG_URL__", ad["bg"])
    html_content = html_content.replace("__BG_POS__", ad["bg_pos"])
    html_content = html_content.replace("__LINE_1__", ad["line1"])
    html_content = html_content.replace("__PILL__", ad["pill"])
    html_content = html_content.replace("__LINE_2__", ad["line2"])
    html_content = html_content.replace("__ACCENT_COLOR__", ad["accent_color"])
    html_content = html_content.replace("__QUALIFIER__", ad["qualifier"])
    html_content = html_content.replace("__SUPPORT__", ad["support"])
    html_content = html_content.replace("__LOGO_URL__", logo_path)
    html_content = html_content.replace("__AREA__", ad["area"])

    html_file = os.path.join(ARTIFACT_DIR, f"{ad['id']}.html")
    png_file = os.path.join(ARTIFACT_DIR, f"{ad['id']}.png")
    
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    cmd = [
        "/usr/bin/google-chrome",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=1080,1080",
        f"--screenshot={png_file}",
        html_file
    ]
    subprocess.run(cmd, check=True)
    print(f"[OK] Rendered {png_file}")
