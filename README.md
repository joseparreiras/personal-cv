# Personal CV - LaTeX Class System

A professional CV system built with LaTeX that supports multiple languages (English and Portuguese) with automatic data loading from JSON files and modular organization.

## 📁 File Organization

```
personal-cv/
├── 📄 cvclass.cls                    # Main LaTeX class file (minimal, loads modules)
├── 📄 main.tex                       # Main LaTeX document
├── 📁 data/                          # All CV data (JSON + generated LaTeX)
│   ├── 📁 english/
│   │   ├── cv_data_en.json          # English CV data (source)
│   │   └── cv_data_en.tex           # Generated LaTeX commands
│   └── 📁 portuguese/
│       ├── cv_data_pt.json          # Portuguese CV data (source)
│       └── cv_data_pt.tex           # Generated LaTeX commands
├── 📁 assets/                        # Supporting assets
│   ├── 📁 fonts/                     # Custom fonts
│   └── 📁 modules/                   # Modular LaTeX components
│       ├── packages.tex              # All package requirements
│       ├── language.tex              # Language options and definitions
│       ├── theme.tex                 # Styling, colors, fonts, geometry
│       └── commands.tex              # All CV section commands
├── 📁 scripts/                       # Build scripts
│   └── json_to_latex.py             # JSON to LaTeX converter
├── 📁 examples/                      # Example CV templates
│   ├── cv-simple-en.tex             # English CV template
│   └── cv-simple-pt.tex             # Portuguese CV template
├── 📁 build/                         # Build output (PDFs only)
└── 📁 .vscode/                       # Editor settings
```

## 🚀 Quick Start

### Option 1: Automated Build (Recommended)

**Using Makefile:**
```bash
# Build both CVs (automatically converts JSON first)
make all

# Build individual CVs
make english
make portuguese

# Clean build artifacts
make clean

# Force rebuild everything
make rebuild

# Show help
make help
```

**Using Build Script:**
```bash
# Build both CVs (automatically converts JSON first)
./build.sh all

# Build individual CVs
./build.sh english
./build.sh portuguese

# Clean build artifacts
./build.sh clean

# Show help
./build.sh help
```

**Note**: The build process automatically cleans auxiliary files (`.aux`, `.log`, `.out`) after compilation, keeping only the final PDFs in the build directory.

### Option 2: Manual Build

**English Version:**
```bash
xelatex -output-directory=build examples/cv-simple-en.tex
```

**Portuguese Version:**
```bash
xelatex -output-directory=build examples/cv-simple-pt.tex
```

### Update CV Data

1. Edit the JSON files in `data/english/` or `data/portuguese/`
2. **Automated**: Just run `make all` or `./build.sh all` (converts JSON automatically)
3. **Manual**: Run the conversion script:
   ```bash
   python3 scripts/json_to_latex.py data/english/cv_data_en.json data/english/cv_data_en.tex
   python3 scripts/json_to_latex.py data/portuguese/cv_data_pt.json data/portuguese/cv_data_pt.tex
   ```
4. Recompile your CV

**All content is now centralized in JSON files**, including bio text and research data. No separate content files are needed.

## 📝 Usage

### Creating a New CV Document

```latex
\documentclass[english]{cvclass}  % or [portuguese]

\begin{document}
\makecvtitle
\makepersonal
\makebio
\makeeducation
\makework
\makeresearch
\makeawards
\makelanguages
\makeskills
\end{document}
```

### Available Commands

- `\makecvtitle` - Generates the CV title
- `\makepersonal` - Personal information section
- `\makebio` - Professional bio section
- `\makeeducation` - Education history
- `\makework` - Work experience
- `\makeresearch` - Research and publications
- `\makeawards` - Awards and scholarships
- `\makelanguages` - Language skills
- `\makeskills` - Technical skills

## 🔧 Customization

### Adding New Sections

1. Add data to the JSON files
2. Update the Python script to generate LaTeX commands
3. Add new `\make...` commands to `assets/modules/commands.tex`

### Styling

- Fonts: Custom Fontin fonts in `assets/fonts/`
- Styling: LaTeX packages and theme in `assets/modules/theme.tex`
- Colors: Northwestern purple theme

### Modular Organization

The system is organized into modular components:
- **`packages.tex`**: All package requirements
- **`language.tex`**: Language options and section titles
- **`theme.tex`**: Styling, colors, fonts, geometry
- **`commands.tex`**: All CV section commands

This makes the code more maintainable and easier to customize.

## 📊 Data Structure

The JSON files contain structured data for each CV section:

```json
{
  "personal": { ... },
  "bio": "...",
  "education": [ ... ],
  "work_experience": [ ... ],
  "research": {
    "publications": [ ... ],
    "working_papers": [ ... ]
  },
  "projects": [ ... ],
  "scholarships": [ ... ],
  "languages": [ ... ],
  "skills": [ ... ]
}
```

**All content is centralized** in the JSON files, including bio text and research data (publications, working papers, projects).

## 🛠️ Requirements

- **LaTeX Distribution**: XeLaTeX with fontspec support
- **Python**: 3.6+ for the conversion script
- **Fonts**: Fontin font family (included)

## 🔄 Workflow

1. **Edit Data**: Modify JSON files in `data/` directory
2. **Convert**: Run `python scripts/json_to_latex.py` (or use `make all`)
3. **Compile**: Use XeLaTeX to generate PDFs
4. **Clean**: Auxiliary files are automatically cleaned
5. **Output**: Find generated PDFs in `build/` directory

## 📚 Features

- ✅ **Multi-language Support**: English and Portuguese
- ✅ **Data-Driven**: JSON-based content management
- ✅ **Automated Build**: Python script for data conversion
- ✅ **Professional Styling**: Northwestern University theme
- ✅ **Modular Design**: Easy to extend and customize
- ✅ **Version Control Ready**: Clean file organization
- ✅ **Centralized Content**: All data in JSON files (no separate content files)
- ✅ **Auto-Clean Build**: Automatic cleanup of auxiliary files
- ✅ **Organized Structure**: Modular LaTeX components

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Update documentation
5. Submit a pull request

## 📄 License

This project is for personal use. The Fontin fonts are included for convenience but may have their own licensing terms.

---

**Maintained by**: José Antunes Neto  
**Last Updated**: September 2024
