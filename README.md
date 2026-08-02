# Machine Learning Applications for Terminal Complex Reservoir Water Quality in Biskra, Algeria

Academic book companion website for the monograph **"Machine Learning Applications for Terminal Complex Reservoir Water Quality in Biskra, Algeria"** (120 pages, 6 chapters) by Dr. Azzeddine Reghais (PhD Hydrogeology, Jijel University).

This website complements Dr. Reghais' existing personal academic site at [reghais.github.io/reghais-azzeddine](https://reghais.github.io/reghais-azzeddine) and is hosted on GitHub Pages.

---

## Features

- **Jekyll Site** using the modern and responsive **Just the Docs** theme.
- **Built-in Search:** Fully enabled search functionality for chapters, datasets, and pages.
- **Left Sidebar Navigation & Table of Contents:** Easy access to all sections.
- **Interactive Resources:** Gallery of maps/heatmaps and links to research datasets.
- **PDF Preprints:** Download links for each chapter.
- **Academic Citation:** Easy BibTeX citation blocks.

---

## How to Run Locally

To preview or run this website on your local machine, follow the steps below:

### Prerequisites

Ensure you have the following installed on your system:
- **Ruby** (version 3.0 or higher recommended)
- **Bundler** (`gem install bundler`)

### Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/reghais/ml-water-quality-biskra.git
   cd ml-water-quality-biskra
   ```

2. **Configure Bundler path locally (optional but recommended to avoid permission issues):**
   ```bash
   bundle config set --local path 'vendor/bundle'
   ```

3. **Install the dependencies:**
   ```bash
   bundle install
   ```

4. **Serve the site locally:**
   ```bash
   bundle exec jekyll serve
   ```

5. **View in browser:**
   Open your browser and navigate to `http://localhost:4000/ml-water-quality-biskra/`.

---

## Directory Structure

```
.
├── .github/workflows/   # GitHub Actions configuration for automated deployment
├── _config.yml          # Site metadata, navigation, and theme configuration
├── _includes/           # Custom theme layout overrides (header, footers)
├── assets/
│   ├── css/             # Custom SCSS / CSS
│   └── pdfs/            # Chapter PDF downloads
├── chapters/            # Chapter markdown pages
├── data/                # Hydrogeochemical datasets used in modeling
├── index.md             # Homepage with abstract and keywords
├── Gemfile              # Bundled gems (Jekyll, Just the Docs theme)
└── README.md            # Local setup & configuration guide
```

---

## License & Citation

Please see the [References]({{ "/references" | relative_url }}) page for details on how to cite the monograph in academic research.
