import os
import subprocess

ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/beb6262c-0a74-4092-a1cb-418dc305d09a"
BRAND_DIR = "/home/antigravity/lleodumont/projetos/brand"

logo_path = f"file://{BRAND_DIR}/logo.webp"
bg1 = f"file://{BRAND_DIR}/bg_clean_01.png"
bg2 = f"file://{BRAND_DIR}/bg_clean_02.png"
bg3 = f"file://{BRAND_DIR}/bg_clean_03.png"

ads = [
    {
        "id": "arte_petri_brandt_estilo_01",
        "bg": bg1,
        "line1": "Saiba que você",
        "pill": "pode alongar",
        "line2": "sua dívida rural",
        "accent_color": "#2DD4BF",  # Teal sofisticado igual ao image.png
        "qualifier": "Para dívidas rurais acima de R$500.000.",
        "support": "A legislação do crédito rural prevê a prorrogação das parcelas mantendo os juros originais contratados.",
        "area": "DIREITO DO AGRONEGÓCIO"
    },
    {
        "id": "arte_petri_brandt_estilo_02",
        "bg": bg2,
        "line1": "Cédula de Crédito:",
        "pill": "você pode alongar",
        "line2": "o prazo das parcelas",
        "accent_color": "#D4A359",  # Ouro fosco elegante institucional
        "qualifier": "Para dívidas rurais acima de R$500.000.",
        "support": "A Súmula 298 do STJ e o Manual de Crédito Rural asseguram o direito de readequar o cronograma de pagamento.",
        "area": "DEFESA DO PRODUTOR RURAL"
    },
    {
        "id": "arte_petri_brandt_estilo_03",
        "bg": bg3,
        "line1": "Dificuldade na safra?",
        "pill": "saiba como alongar",
        "line2": "o financiamento",
        "accent_color": "#C2A691",  # Areia institucional
        "qualifier": "Para dívidas rurais acima de R$500.000.",
        "support": "Em casos de quebra de safra ou oscilação de mercado, o produtor tem direito à repactuação dos vencimentos.",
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

  /* Imagem de Fundo 100% nítida e natural */
  .bg-image {
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    background-image: url('__BG_URL__');
    background-size: cover;
    background-position: center;
    z-index: 1;
  }

  /* Gradiente ultra suave SOMENTE na metade direita. O produtor à esquerda fica 100% nítido, natural e iluminado */
  .right-shade-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 1080px;
    height: 1080px;
    background: linear-gradient(to right, 
      rgba(0,0,0,0) 0%, 
      rgba(0,0,0,0) 38%, 
      rgba(15, 23, 42, 0.42) 55%, 
      rgba(12, 18, 34, 0.82) 75%, 
      rgba(10, 15, 28, 0.96) 100%
    );
    z-index: 2;
  }

  /* Bloco de Headline no Canto Superior Direito com TEXTO GRANDE e sem efeitos de neon */
  .headline-block {
    position: absolute;
    top: 52px;
    right: 48px;
    width: 510px;
    z-index: 10;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }

  .line-serif-1 {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 64px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.05;
    letter-spacing: -0.5px;
  }

  /* Pílula translúcida fosca compacta (Exata réplica de image.png, sem neon) */
  .pill-badge-wrap {
    margin: 8px 0;
  }

  .pill-badge {
    display: inline-block;
    padding: 2px 24px 6px 24px;
    background: rgba(255, 255, 255, 0.12);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1.8px solid rgba(255, 255, 255, 0.45);
    border-radius: 999px;
  }

  .pill-badge span {
    font-family: 'Playfair Display', Georgia, serif;
    font-style: italic;
    font-weight: 600;
    font-size: 52px;
    color: #FFFFFF;
    letter-spacing: 0.5px;
  }

  .line-serif-2 {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 64px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.05;
    letter-spacing: -0.5px;
  }

  /* Linha fina sólida de acento (sem neon, fosca e limpa) */
  .accent-rule {
    width: 320px;
    height: 4px;
    background: __ACCENT_COLOR__;
    margin: 16px 0 18px 0;
    border-radius: 2px;
  }

  /* Filtro Mandatório: TEXTO BEM MAIOR e de fácil leitura no celular */
  .qualifier-pill {
    background: #17203D; /* Azul escuro oficial da marca */
    border: 1.8px solid rgba(194, 166, 145, 0.7);
    border-left: 6px solid __ACCENT_COLOR__;
    border-radius: 8px;
    padding: 13px 18px;
    margin-bottom: 14px;
    width: 100%;
  }

  .qualifier-text {
    font-family: 'Rubik', sans-serif;
    font-size: 24px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.2px;
    line-height: 1.25;
  }

  /* Subtexto Jurídico com Fonte Maior e sem promessa exagerada */
  .support-text {
    font-family: 'DM Sans', sans-serif;
    font-size: 18px;
    font-weight: 500;
    color: #E2E8F0;
    line-height: 1.4;
    margin-bottom: 20px;
    padding-left: 2px;
  }

  /* Botão CTA Direto para WhatsApp (Maior, Limpo e sem neon) */
  .cta-badge {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    background: #FFFFFF;
    color: #0F172A;
    padding: 14px 26px;
    border-radius: 999px;
    font-family: 'Rubik', sans-serif;
    font-weight: 800;
    font-size: 15.5px;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }

  .cta-badge svg {
    width: 22px;
    height: 22px;
    fill: #25D366;
  }

  .cta-subtext {
    margin-top: 10px;
    font-family: 'Rubik', sans-serif;
    font-size: 14.5px;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -0.1px;
    white-space: nowrap;
  }

  /* Canto Inferior Direito Curvado (IDÊNTICO ao image.png, sem glow de neon) */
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
    filter: brightness(0) invert(1); /* 100% branca e nítida */
    margin-bottom: 12px;
  }

  .corner-divider {
    width: 180px;
    height: 1.5px;
    background: rgba(194, 166, 145, 0.75);
    margin-bottom: 9px;
  }

  .corner-area {
    font-family: 'Rubik', sans-serif;
    font-size: 12.5px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #F1F5F9;
    text-transform: uppercase;
    margin-bottom: 3px;
  }

  .corner-oab {
    font-family: 'DM Sans', sans-serif;
    font-size: 11.5px;
    font-weight: 500;
    letter-spacing: 1px;
    color: #CBD5E1;
  }
</style>
</head>
<body>

  <!-- Imagem de Fundo (Produtor à esquerda, cara 100% desobstruída e iluminada) -->
  <div class="bg-image"></div>
  <div class="right-shade-overlay"></div>

  <!-- Bloco de Texto Superior Direito (Fontes Maiores, sem neon) -->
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
      <!-- Fundo Sólido Ink Blue elegante da banca -->
      <path d="M500 0 C310 30 145 150 0 395 L500 395 Z" fill="#141C33"/>
      <path d="M500 0 C310 30 145 150 0 395" stroke="__ACCENT_COLOR__" stroke-width="2.5" fill="none"/>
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
