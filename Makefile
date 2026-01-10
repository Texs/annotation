# Makefile for satellite image annotation tools repository

.PHONY: help check-links update-readme install-dev

help:
	@echo "Available commands:"
	@echo "  make check-links    - Check for broken links in README.md"
	@echo "  make update-readme  - Update README.md with improved formatting"
	@echo "  make install-dev    - Install development dependencies"
	@echo "  make help           - Show this help message"

check-links:
	npx markdown-link-check README.md

update-readme:
	python scripts/update_readme.py

install-dev:
	npm install

# Default target
all: help