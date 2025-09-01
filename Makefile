# Makefile for Personal CV LaTeX Project
# Automatically converts JSON to LaTeX before building

# Variables
PYTHON = python3
XELATEX = xelatex
BUILD_DIR = build
SCRIPTS_DIR = scripts
DATA_DIR = data

# JSON files
EN_JSON = $(DATA_DIR)/english/cv_data_en.json
PT_JSON = $(DATA_DIR)/portuguese/cv_data_pt.json

# Generated LaTeX files
EN_TEX = $(DATA_DIR)/english/cv_data_en.tex
PT_TEX = $(DATA_DIR)/portuguese/cv_data_pt.tex

# Example files
EN_EXAMPLE = examples/cv-simple-en.tex
PT_EXAMPLE = examples/cv-simple-pt.tex

# PDF outputs
EN_PDF = $(BUILD_DIR)/cv-simple-en.pdf
PT_PDF = $(BUILD_DIR)/cv-simple-pt.pdf

# Default target
.PHONY: all clean help

all: $(EN_PDF) $(PT_PDF)

# Convert JSON to LaTeX
$(EN_TEX): $(EN_JSON) $(SCRIPTS_DIR)/json_to_latex.py
	@echo "Converting English JSON to LaTeX..."
	$(PYTHON) $(SCRIPTS_DIR)/json_to_latex.py $(EN_JSON) $(EN_TEX)

$(PT_TEX): $(PT_JSON) $(SCRIPTS_DIR)/json_to_latex.py
	@echo "Converting Portuguese JSON to LaTeX..."
	$(PYTHON) $(SCRIPTS_DIR)/json_to_latex.py $(PT_JSON) $(PT_TEX)

# Build PDFs
$(EN_PDF): $(EN_TEX) $(EN_EXAMPLE)
	@echo "Building English CV..."
	$(XELATEX) -interaction=nonstopmode -output-directory=$(BUILD_DIR) $(EN_EXAMPLE)
	@echo "Cleaning auxiliary files..."
	rm -f $(BUILD_DIR)/*.aux $(BUILD_DIR)/*.log $(BUILD_DIR)/*.out

$(PT_PDF): $(PT_TEX) $(PT_EXAMPLE)
	@echo "Building Portuguese CV..."
	$(XELATEX) -interaction=nonstopmode -output-directory=$(BUILD_DIR) $(PT_EXAMPLE)
	@echo "Cleaning auxiliary files..."
	rm -f $(BUILD_DIR)/*.aux $(BUILD_DIR)/*.log $(BUILD_DIR)/*.out

# Individual targets
english: $(EN_PDF)
portuguese: $(PT_PDF)

# Clean auxiliary files only
clean-aux:
	@echo "Cleaning auxiliary files..."
	rm -f $(BUILD_DIR)/*.aux $(BUILD_DIR)/*.log $(BUILD_DIR)/*.out

# Clean build artifacts
clean:
	@echo "Cleaning build artifacts..."
	rm -f $(BUILD_DIR)/*.aux $(BUILD_DIR)/*.log $(BUILD_DIR)/*.out
	rm -f $(EN_TEX) $(PT_TEX)

# Clean everything including PDFs
clean-all: clean
	@echo "Cleaning all generated files..."
	rm -f $(BUILD_DIR)/*.pdf

# Force rebuild (removes generated .tex files)
rebuild: clean-all all

# Help
help:
	@echo "Available targets:"
	@echo "  all        - Build both English and Portuguese CVs"
	@echo "  english    - Build only English CV"
	@echo "  portuguese - Build only Portuguese CV"
	@echo "  clean-aux  - Remove auxiliary files only (aux, log, out)"
	@echo "  clean      - Remove build artifacts and generated .tex files"
	@echo "  clean-all  - Remove all generated files including PDFs"
	@echo "  rebuild    - Force rebuild everything"
	@echo "  help       - Show this help message"
	@echo ""
	@echo "Usage examples:"
	@echo "  make all          # Build both CVs (auto-cleans aux files)"
	@echo "  make english      # Build only English CV (auto-cleans aux files)"
	@echo "  make clean-aux    # Clean auxiliary files only"
	@echo "  make clean        # Clean build artifacts and .tex files"
	@echo "  make rebuild      # Force rebuild everything"
