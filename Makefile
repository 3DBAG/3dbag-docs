.PHONY: help setup gen build serve preview clean

setup: ## Install the dependencies
	uv sync
	npm install

PYTHON ?= uv run

gen: ## Generate the attribute and layer documentation pages
	$(PYTHON) scripts/generate_layers_docs.py . "nl"
	$(PYTHON) scripts/generate_layers_docs.py . "en"
	$(PYTHON) scripts/generate_attribute_doc.py --lang "nl" --root .
	$(PYTHON) scripts/generate_attribute_doc.py --lang "en" --root .

build: gen ## Build the static site into ./dist
	npm run build

serve: gen ## Serve the site locally (live-reloaded) at http://localhost:4321
	npm run dev

preview: build ## Build and serve the built site (needed to test search)
	npm run preview

clean: ## Remove the build output
	rm -rf dist
