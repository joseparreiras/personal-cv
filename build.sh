#!/bin/bash
# Build script for Personal CV LaTeX Project
# Automatically converts JSON to LaTeX before building

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
PYTHON="python3"
XELATEX="xelatex"
BUILD_DIR="build"
SCRIPTS_DIR="scripts"
DATA_DIR="data"

# Functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required files exist
check_dependencies() {
    log_info "Checking dependencies..."
    
    if ! command -v $PYTHON &> /dev/null; then
        log_error "Python3 not found. Please install Python3."
        exit 1
    fi
    
    if ! command -v $XELATEX &> /dev/null; then
        log_error "XeLaTeX not found. Please install TeX Live or MiKTeX."
        exit 1
    fi
    
    if [ ! -f "$SCRIPTS_DIR/json_to_latex.py" ]; then
        log_error "JSON to LaTeX script not found at $SCRIPTS_DIR/json_to_latex.py"
        exit 1
    fi
    
    log_success "All dependencies found"
}

# Convert JSON to LaTeX
convert_json_to_latex() {
    log_info "Converting JSON files to LaTeX..."
    
    # English
    if [ -f "$DATA_DIR/english/cv_data_en.json" ]; then
        log_info "Converting English JSON..."
        $PYTHON $SCRIPTS_DIR/json_to_latex.py \
            "$DATA_DIR/english/cv_data_en.json" \
            "$DATA_DIR/english/cv_data_en.tex"
        log_success "English JSON converted"
    else
        log_warning "English JSON file not found"
    fi
    
    # Portuguese
    if [ -f "$DATA_DIR/portuguese/cv_data_pt.json" ]; then
        log_info "Converting Portuguese JSON..."
        $PYTHON $SCRIPTS_DIR/json_to_latex.py \
            "$DATA_DIR/portuguese/cv_data_pt.json" \
            "$DATA_DIR/portuguese/cv_data_pt.tex"
        log_success "Portuguese JSON converted"
    else
        log_warning "Portuguese JSON file not found"
    fi
}

# Build PDF
build_pdf() {
    local example_file="$1"
    local output_name="$2"
    
    if [ ! -f "$example_file" ]; then
        log_error "Example file not found: $example_file"
        return 1
    fi
    
    log_info "Building $output_name..."
    
    # Create build directory if it doesn't exist
    mkdir -p "$BUILD_DIR"
    
    # Build with XeLaTeX
    $XELATEX -interaction=nonstopmode -output-directory="$BUILD_DIR" "$example_file"
    
    if [ $? -eq 0 ]; then
        log_success "$output_name built successfully"
    else
        log_error "Failed to build $output_name"
        return 1
    fi
}

# Clean build artifacts
clean_build() {
    log_info "Cleaning build artifacts..."
    rm -f "$BUILD_DIR"/*.aux "$BUILD_DIR"/*.log "$BUILD_DIR"/*.out
    log_success "Build artifacts cleaned"
}

# Clean all generated files
clean_all() {
    log_info "Cleaning all generated files..."
    rm -f "$BUILD_DIR"/*.pdf
    rm -f "$DATA_DIR/english/cv_data_en.tex"
    rm -f "$DATA_DIR/portuguese/cv_data_pt.tex"
    log_success "All generated files cleaned"
}

# Main function
main() {
    case "${1:-all}" in
        "english")
            check_dependencies
            convert_json_to_latex
            build_pdf "examples/cv-simple-en.tex" "English CV"
            ;;
        "portuguese")
            check_dependencies
            convert_json_to_latex
            build_pdf "examples/cv-simple-pt.tex" "Portuguese CV"
            ;;
        "all")
            check_dependencies
            convert_json_to_latex
            build_pdf "examples/cv-simple-en.tex" "English CV"
            build_pdf "examples/cv-simple-pt.tex" "Portuguese CV"
            log_success "All CVs built successfully!"
            ;;
        "clean")
            clean_build
            ;;
        "clean-all")
            clean_all
            ;;
        "help"|"-h"|"--help")
            echo "Usage: $0 [command]"
            echo ""
            echo "Commands:"
            echo "  all        - Build both English and Portuguese CVs (default)"
            echo "  english    - Build only English CV"
            echo "  portuguese - Build only Portuguese CV"
            echo "  clean      - Remove build artifacts (aux, log, out files)"
            echo "  clean-all  - Remove all generated files including PDFs"
            echo "  help       - Show this help message"
            echo ""
            echo "Examples:"
            echo "  $0              # Build both CVs"
            echo "  $0 english      # Build only English CV"
            echo "  $0 clean        # Clean build artifacts"
            ;;
        *)
            log_error "Unknown command: $1"
            echo "Use '$0 help' for usage information"
            exit 1
            ;;
    esac
}

# Run main function with all arguments
main "$@"
